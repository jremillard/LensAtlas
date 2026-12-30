# Zoom lens, 13 elements, 69.9965 to 89.9962 mm

- lens: US5082360A/embodiment-4-with-converter
- source: US5082360A
- example: Table 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 69.9965 to 89.9962
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compound zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 69.9965 to 89.9962 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.09 behind surface 12, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d14 | d24 |
|---|---|---|---|
| 1 | 69.9965 | 2.0227 | 40.1206 |
| 2 | 79.9971 | 1.474 | 48.7849 |
| 3 | 89.9962 | 1.0473 | 57.4479 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.62 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.324 | 2.8 | air |  |
| 3 | 17.714 | 4.8 | 1.67163 / 38.9 | element 2 |
| 4 | -173.449 | 2.5 | air |  |
| 5 | -20.925 | 4.2 | 1.79668 / 45.4 | element 3 |
| 6 | -27.098 | 1.3 | air |  |
| 7 | 59.63 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 8.97 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -58.411 | 1.2 | air |  |
| 10 | 47.49 | 4.6 | 1.51823 / 59 | element 6 |
| 11 | -9.869 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.745 | 2.18 | air |  |
| 13 | -21.772 | 1.2 | 1.51823 / 59 | element 8 |
| 14 | -18.012 | d14 | air |  |
| 15 | -56.933 | 3.3 | 1.57501 / 41.5 | element 9 |
| 16 | -14.612 | 1.4 | air |  |
| 17 | -14.509 | 2.3 | 1.6172 / 54 | element 10 |
| 18 | 2309.522 | 4.4 | air |  |
| 19 | -11.194 | 1 | 1.62374 / 47.1 | element 11 |
| 20 | -36.683 | 1.8 | air |  |
| 21 | 36.088 | 2.5 | 1.58144 / 40.8 | element 12 |
| 22 | -25.039 | 0.3 | air |  |
| 23 | -27.469 | 1 | 1.7481 / 52.3 | element 13 |
| 24 | 39.665 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.9965 | mm | 0.28 | printed | Table 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.1206 | mm | 0.419979 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 79.9971 | mm | 0.32 | printed | Table 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.7849 | mm | 0.4799826 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 89.9962 | mm | 0.36 | printed | Table 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.4479 | mm | 0.5399772 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between lenses L7 and L8. The place in this space is not printed.
- This is the zoom lens with the conversion lens of embodiment 4 behind it; the file embodiment-4 is
  the same lens without it. A small converter behind the zoom lens slides in and gives a second,
  longer zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
