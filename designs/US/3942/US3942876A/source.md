# Telephoto lens

- source: US3942876A
- kind: patent
- country: US
- number: 3942876
- inventor: Ellis I. Betensky
- owner: Ponder & Best, Inc.
- published: 1976-03-09
- filed: 1974-05-09
- language: English
- text: text.md, complete
- rights: published US patent. The text is not covered by the MIT license.

## Links

- [PDF at the US patent office](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3942876)
- SHA-256 of the PDF without its `/CreationDate` line, which holds the time of the download:
  `5173eadefed66924208e0ce8f7409d451795ea7d93b08d5c30edc94592f210bc`

## Video

- [Telephoto Prime Lens Design: A Patent Study](https://www.youtube.com/watch?v=DPVd1hPC5OQ)
- Channel: Stephen Remillard, https://www.youtube.com/channel/UC4I_N8mU5clQgQL6wMPA4jg (@stephenremillard1)
- Uploaded: 2023-04-26. Read by an AI: 2026-12-27.
- Program in the video: Zemax OpticStudio 21.3.2.

The video enters table IV in Zemax. The values with evidence `zemax` in [table-4](table-4/lens.md) are from it:

| time | screen | values |
|---|---|---|
| 5:36 | lens data and system data, object at 2372 mm | f_video, epd_video, the spaces and the stop of position `video` |
| 6:55 and 7:46 | Seidel coefficients | S1 to S5 of every surface and their sums |
| 9:10 | wavefront map, on the axis | wavefront_pv, wavefront_rms |

No frames or transcript are kept here. If the video is gone, the numbers can still be checked: a ray
trace that shares no code with Zemax, Optiland or RayOptics gives the same ones.

## Lenses in this file

- [table-1](table-1/lens.md)
- [table-2](table-2/lens.md)
- [table-3](table-3/lens.md)
- [table-4](table-4/lens.md)

Table V is left out: it gives a focal length of 530 mm where the patent prints 200.
