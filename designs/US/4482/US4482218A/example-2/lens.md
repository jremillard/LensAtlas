# Zoom lens, 14 elements, 14.001 to 66.506 mm

- lens: US4482218A/example-2
- source: US4482218A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.001 to 66.506
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 14.001 to 66.506 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d14 | d28 |
|---|---|---|---|---|---|
| 1 | 14.001 | 1.187 | 22.277 | 7.295 | 13.019 |
| 2 | 29.403 | 14.8922 | 16.224 | -0.3572 | 13.019 |
| 3 | 66.506 | 21.8441 | 1.6398 | 7.2751 | 13.019 |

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
| 15 | infinity | 7.5 | 1.51633 / 64.1 | element 9 |
| 16 | infinity | 2 | air |  |
| 17 | infinity | 1.68 | air | stop |
| 18 | 21.818 | 3.45 | 1.62041 / 60.3 | element 10 |
| 19 | 116.33 | 7.37 | air |  |
| 20 | infinity | 4.25 | air |  |
| 21 | -86.174 | 4.2 | 1.80518 / 25.4 | element 11 |
| 22 | 15.402 | 3.88 | air |  |
| 23 | 30.872 | 4.03 | 1.60311 / 60.7 | element 12 |
| 24 | -34.423 | 0.5 | air |  |
| 25 | 26.715 | 4.88 | 1.57135 / 53 | element 13 |
| 26 | -46.357 | 2 | air |  |
| 27 | infinity | 6 | 1.51633 / 64.1 | element 14 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.001 | mm | 0.056 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.019 | mm | 0.084006 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 29.403 | mm | 0.118 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.019 | mm | 0.176418 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 66.506 | mm | 0.266 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 13.019 | mm | 0.399036 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 20 is a second, fixed diaphragm. The two plates of glass with an index of 1.51633 are the
  prism for the finder and the stripe filter.
- The space l_3 is printed as -0.3572 at the middle position. A real lens cannot overlap the prism,
  but the three spaces add up to 30.759 at each position and the focal length and back focus come
  out as printed only with this value. It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
