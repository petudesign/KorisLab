// Reads one JSON file. An error status throws, so each caller can show its own failure state.
export async function fetchJson(url,{signal,message='Data unavailable'}={}){
 const response=await fetch(url,{signal});
 if(!response.ok)throw new Error(`${message} (${response.status})`);
 return response.json();
}
// Keeps one promise per key; a failed load is forgotten so the next call tries again.
export function cachedRequest(cache,key,load){
 if(!cache.has(key))cache.set(key,load().catch(error=>{cache.delete(key);throw error;}));
 return cache.get(key);
}
