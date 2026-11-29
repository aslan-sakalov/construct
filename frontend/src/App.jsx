import { useEffect, useState } from 'react'

function App(){

  const [status,setStatus] =useState('Connecting...')

  useEffect(()=>{
    fetch('api/health/')
    .then(response=>{
      if(!response.ok){
        throw new Error('Backend request failed')
      }
      return response.json()
    })
    .then(data =>setStatus(data.message))
    .catch(()=>setStatus('Backend unavailable'))
  },[])

  return(
    <main>
      <h1>Construct</h1>
      <p>{status}</p>
    </main>
  )
}

export default App