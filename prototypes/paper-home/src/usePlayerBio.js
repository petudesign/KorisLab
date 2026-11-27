import {useEffect,useState} from 'react';
import {fetchJson,cachedRequest} from './lib/fetchJson';
const cache=new Map();
export function usePlayerBio(leagueId,seasonId,playerId){
 const key=`${leagueId}-${seasonId}`;
 const [result,setResult]=useState(null);
 useEffect(()=>{
  let cancelled=false;
  const request=cachedRequest(cache,key,()=>fetchJson(`/data/profiles/${key}.json`,{message:'Profile data unavailable'}).then(data=>{
   if(data.schema_version!=='0.1'||data.season_id!==seasonId||data.league_id!==(leagueId==='men'?'korisliiga':'naisten-korisliiga'))throw new Error('Profile dataset mismatch');
   return data;
  }));
  request.then(data=>{if(!cancelled)setResult({key,data});}).catch(()=>{if(!cancelled)setResult({key,data:null});});
  return()=>{cancelled=true;};
 },[key,leagueId,seasonId]);
 return result?.key===key?result.data?.players[playerId]||null:null;
}
