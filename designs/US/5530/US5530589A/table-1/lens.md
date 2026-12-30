# Zoom lens with image stabilization, 9 elements, 36.1 to 55.2 mm

- lens: US5530589A/table-1
- source: US5530589A
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.091 to 55.1669
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens having anti-vibration optical system".
It has 9 elements with spherical surfaces only. The focal length is 36.091 to 55.1669 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d13 | d19 |
|---|---|---|---|
| 1 | 36.091 | 7.4882 | 9.4425 |
| 2 | 55.1669 | 1.5392 | 27.6902 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.26 | 3.3 | 1.6516 / 58.5 | element 1 |
| 2 | 800 | 1.82 | air |  |
| 3 | -42.088 | 3 | 1.79668 / 45.4 | element 2 |
| 4 | 12.222 | 0.98 | air |  |
| 5 | 13.71 | 5.9 | 1.58267 / 46.5 | element 3 |
| 6 | 2216.284 | 0.3 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -65 | 3 | 1.6228 / 57 | element 4 |
| 9 | -9.896 | 1.7 | 1.86074 / 23 | element 5 |
| 10 | -15.299 | 0.1 | air |  |
| 11 | 23.067 | 1.28 | 1.6727 / 32.2 | element 6 |
| 12 | 62.243 | 1.2 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -36.92 | 2.7 | 1.79504 / 28.6 | element 7 |
| 15 | -17.224 | 1.7 | air |  |
| 16 | -17.886 | 1.2 | 1.80384 / 33.9 | element 8 |
| 17 | -36.726 | 2.3 | air |  |
| 18 | -14.311 | 1.3 | 1.79668 / 45.4 | element 9 |
| 19 | -77.53 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.091 | mm | 0.144 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.4425 | mm | 0.216546 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 55.1669 | mm | 0.221 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.6902 | mm | 0.3310014 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Shifting the rear part of the first group (surfaces 8 to 12) sideways by 0.10 mm moves the picture
  by 0.14 mm at 36.1 mm and by 0.21 mm at 55.2 mm.
- Surface 13 is a second, fixed diaphragm in front of the last group.
- The table was read by an AI from the text of the patent and traced before it was taken.
