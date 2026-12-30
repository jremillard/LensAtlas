# Zoom lens, 13 elements, 70.0001 to 90.0011 mm

- lens: US5082360A/embodiment-5-with-converter
- source: US5082360A
- example: Table 8 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.0001 to 90.0011
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compound zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 70.0001 to 90.0011 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.005 behind surface 12, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d14 | d24 |
|---|---|---|---|
| 1 | 70.0001 | 4.096 | 40.3052 |
| 2 | 79.9993 | 3.5168 | 48.9369 |
| 3 | 90.0011 | 3.0662 | 57.5709 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.763 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.223 | 2.8 | air |  |
| 3 | 17.804 | 4.8 | 1.65128 / 38.2 | element 2 |
| 4 | -117.96 | 2.5 | air |  |
| 5 | -20.603 | 4.2 | 1.79631 / 40.9 | element 3 |
| 6 | -26.173 | 1.3 | air |  |
| 7 | 52.645 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 9.276 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -69.394 | 1.2 | air |  |
| 10 | 51.684 | 4.6 | 1.48749 / 70.4 | element 6 |
| 11 | -10.366 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.798 | 2.01 | air |  |
| 13 | -35.887 | 1.2 | 1.5186 / 70 | element 8 |
| 14 | -25.338 | d14 | air |  |
| 15 | -40.025 | 2.5 | 1.79631 / 40.9 | element 9 |
| 16 | -15.07 | 1.8 | air |  |
| 17 | -12.815 | 1.1 | 1.713 / 53.9 | element 10 |
| 18 | -138.923 | 3.2 | air |  |
| 19 | -13.816 | 2.1 | 1.713 / 54 | element 11 |
| 20 | -49.714 | 1 | air |  |
| 21 | 25.211 | 2 | 1.59507 / 35.5 | element 12 |
| 22 | -73.798 | 0.2 | air |  |
| 23 | -128.098 | 1 | 1.86994 / 39.8 | element 13 |
| 24 | 28.052 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.0001 | mm | 0.28 | printed | Table 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.3052 | mm | 0.4200006 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 79.9993 | mm | 0.32 | printed | Table 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.9369 | mm | 0.4799958 | printed | Table 8 in text.md |
| f_3 | focal length | position 3 | 90.0011 | mm | 0.36 | printed | Table 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.5709 | mm | 0.5400066 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between lenses L7 and L8. The place in this space is not printed.
- This is the zoom lens with the conversion lens of embodiment 5 behind it; the file embodiment-5 is
  the same lens without it. A small converter behind the zoom lens slides in and gives a second,
  longer zoom range.
- The table was read by an AI from the text of the patent and traced before it was taken.
