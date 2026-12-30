# Zoom lens, 13 elements, 13.96 to 66.307 mm

- lens: US4482218A/example-3
- source: US4482218A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.96 to 66.307
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 13.96 to 66.307 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d14 | d26 |
|---|---|---|---|---|---|
| 1 | 13.96 | 1.187 | 22.277 | 14.164 | 12.285 |
| 2 | 29.315 | 14.8922 | 16.224 | 6.5118 | 12.285 |
| 3 | 66.307 | 21.8441 | 1.6398 | 14.1441 | 12.285 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.272 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 39.047 | 7.32 | 1.58913 / 61 | element 2 |
| 3 | -114.42 | 0.15 | air |  |
| 4 | 30.544 | 4.58 | 1.58913 / 61 | element 3 |
| 5 | 106.731 | d5 | air |  |
| 6 | 149.915 | 0.9 | 1.58913 / 61 | element 4 |
| 7 | 12.095 | 2.86 | air |  |
| 8 | -17.698 | 0.9 | 1.6935 / 53.2 | element 5 |
| 9 | 14.436 | 2.87 | 1.80518 / 25.4 | element 6 |
| 10 | 288.052 | d10 | air |  |
| 11 | 52.498 | 1 | 1.64769 / 33.8 | element 7 |
| 12 | 18.896 | 0.47 | air |  |
| 13 | 20.251 | 3.61 | 1.53996 / 59.5 | element 8 |
| 14 | -32.43 | d14 | air |  |
| 15 | infinity | 1.68 | air | stop |
| 16 | 21.772 | 3.45 | 1.62041 / 60.3 | element 9 |
| 17 | 129.827 | 7.37 | air |  |
| 18 | infinity | 4.25 | air |  |
| 19 | -125.019 | 4.2 | 1.80518 / 25.4 | element 10 |
| 20 | 14.537 | 3.88 | air |  |
| 21 | 29.045 | 4.03 | 1.60311 / 60.7 | element 11 |
| 22 | -39.873 | 0.5 | air |  |
| 23 | 25.769 | 4.88 | 1.57135 / 53 | element 12 |
| 24 | -43.219 | 2 | air |  |
| 25 | infinity | 6 | 1.51633 / 64.1 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.96 | mm | 0.0558 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.285 | mm | 0.08376 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 29.315 | mm | 0.117 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 12.285 | mm | 0.17589 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 66.307 | mm | 0.265 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 12.285 | mm | 0.397842 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 18 is a second, fixed diaphragm. The plate of glass at the end is a stripe filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
