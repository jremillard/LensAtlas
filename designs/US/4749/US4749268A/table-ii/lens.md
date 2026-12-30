# Zoom lens, 13 elements, 82.015 to 195.001 mm, f/4.5

- lens: US4749268A/table-ii
- source: US4749268A
- example: Table II in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.015 to 195.001
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Autofocusing zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 82.015 to 195.001 mm at f/4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|
| 1 | 82.015 | 4.5 | 1.73 | 33.756 | 15.511 | 39 |
| 2 | 135.02 | 4.5 | 23.684 | 18.312 | 9 | 39 |
| 3 | 195.001 | 4.5 | 33.516 | 1.48 | 16 | 39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.632 | 3 | 1.785 / 26.06 | element 1 |
| 2 | 54.537 | 7.34 | 1.517 / 64.2 | element 2 |
| 3 | 4989.26 | 0.3 | air |  |
| 4 | 94.866 | 5.15 | 1.517 / 64.2 | element 3 |
| 5 | -570.634 | d5 | air |  |
| 6 | 599.211 | 1.5 | 1.806 / 40.65 | element 4 |
| 7 | 69.969 | 3.1 | air |  |
| 8 | -66.08 | 1.5 | 1.697 / 55.47 | element 5 |
| 9 | 26.68 | 4.51 | 1.785 / 25.71 | element 6 |
| 10 | 83.175 | d10 | air |  |
| 11 | 76.458 | 6.7 | 1.487 / 70.39 | element 7 |
| 12 | -32.5 | 1.2 | 1.785 / 26.06 | element 8 |
| 13 | -53.748 | d13 | air |  |
| 14 | 29.548 | 6.1 | 1.522 / 59.46 | element 9 |
| 15 | -80.198 | 1.5 | 1.743 / 49.21 | element 10 |
| 16 | 233.381 | 4.81 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | infinity | 22 | 1.517 / 64.2 | element 11 |
| 19 | infinity | 18.994 | air |  |
| 20 | -17.538 | 1.6 | 1.743 / 49.21 | element 12 |
| 21 | -51.056 | 0.3 | air |  |
| 22 | 143.799 | 3.4 | 1.517 / 52.1 | element 13 |
| 23 | -58.905 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.015 | mm | 0.328 | printed | Table II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39 | mm | 1.1 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 135.02 | mm | 0.54 | printed | Table II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39 | mm | 1.1 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 195.001 | mm | 0.78 | printed | Table II in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39 | mm | 1.1 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed rounded to three decimals. With them the focal lengths come out 0.5 to 1
  percent too long and the image 0.5 to 1 mm too far back. With the five decimals of the catalog
  glasses of the same Abbe numbers this table gives 82.35, 135.41 and 195.36 mm and an image
  distance of 39.2 to 39.5 mm, nearly as printed; the printed indices are kept here.
- The table prints the back focal length once, for all positions.
- Closest setting at the long end: spaces 33.516, 15.28 and 2.2 mm, magnification -0.1, focal length
  136.674 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
