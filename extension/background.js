// Clicking the toolbar icon opens the tool in a new tab. No permissions needed.
chrome.action.onClicked.addListener(() => {
  chrome.tabs.create({ url: chrome.runtime.getURL('index.html') });
});
