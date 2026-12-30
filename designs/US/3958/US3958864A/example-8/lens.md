# Camera lens, 9 elements, 1 mm, f/2.1

- lens: US3958864A/example-8
- source: US3958864A
- example: Example 8 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.06277 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.27339 | 0.063321 | 1.62299 / 58.06 | element 1 |
| 2 | 0.79256 | 0.401806 | air |  |
| 3 | -2.85344 | 0.536455 | 1.63854 / 55.38 | element 2 |
| 4 | -1.68505 | 0.003623 | air |  |
| 5 | 0.84159 | 0.064739 | 1.744 / 44.77 | element 3 |
| 6 | 0.62461 | 0.310465 | air |  |
| 7 | 0.92793 | 0.315917 | 1.744 / 44.77 | element 4 |
| 8 | -0.6926 | 0.11246 | 1.67003 / 47.12 | element 5 |
| 9 | 1.85739 | 0.113875 | air |  |
| 10 | 2.96048 | 0.180268 | 1.70181 / 41.02 | element 6 |
| 11 | -1.86261 | 0.125539 | air |  |
| 12 | -0.83832 | 0.067324 | 1.84666 / 23.82 | element 7 |
| 13 | 1.79315 | 0.060112 | air |  |
| 14 | -3.02071 | 0.106456 | 1.713 / 53.85 | element 8 |
| 15 | -0.84727 | 0.026605 | air |  |
| 16 | -45.4622 | 0.130335 | 1.78831 / 47.37 | element 9 |
| 17 | -1.163478 | 1.259 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 1.259 | mm | 0.006 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d3 (surface 5) is missing in the text. 0.064739 is calculated from the printed focal
  length; the image distance is then also the printed one. Example 10, nearly the same lens, has
  0.06477.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
