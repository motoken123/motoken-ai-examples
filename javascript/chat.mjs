/**
 * MoToken AI - JavaScript Chat Example
 * OpenAI-compatible API, just change baseURL and apiKey
 */

import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'sk-your-motoken-key',           // Get yours at global.motoken.top
  baseURL: 'https://api.motoken.top/v1',   // OpenAI-compatible endpoint
});

async function main() {
  // Basic chat completion
  const response = await client.chat.completions.create({
    model: 'deepseek-v3.2',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'Write a Node.js Express server with one GET endpoint' },
    ],
    temperature: 0.7,
    max_tokens: 1000,
  });

  console.log('Response:');
  console.log(response.choices[0].message.content);
  console.log(`\nTokens: ${response.usage.total_tokens}`);
}

main().catch(console.error);
