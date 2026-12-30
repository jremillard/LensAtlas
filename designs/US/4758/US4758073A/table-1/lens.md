# Zoom lens, 15 elements, 74 to 196.26 mm, f/2.86 to 4.14

- lens: US4758073A/table-1
- source: US4758073A
- example: Table I in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 74 to 196.26
- f_number: 2.86 to 4.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 74 to 196.26 mm at f/2.86 to 4.14. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d27 |
|---|---|---|---|---|---|
| 1 | 74 | 2.86 | 3.67 | 39.19 | 37.77928 |
| 2 | 133.57 | not given | 10.24 | 16.31 | 51.99031 |
| 3 | 196.26 | 4.14 | 13.86 | 0.5 | 62.43563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.79 | 3 | 1.805 / 25.5 | element 1 |
| 2 | 36.55 | 12.2 | 1.564 / 60.8 | element 2 |
| 3 | -203.97 | 0.1 | air |  |
| 4 | 73.11 | 4 | 1.658 / 50.9 | element 3 |
| 5 | 147.31 | d5 | air |  |
| 6 | 5646.19 | 2 | 1.773 / 49.6 | element 4 |
| 7 | 39.02 | 6.2 | air |  |
| 8 | -44.79 | 2 | 1.713 / 53.9 | element 5 |
| 9 | 36.71 | 6 | 1.805 / 25.5 | element 6 |
| 10 | 1391.85 | d10 | air |  |
| 11 | 118.44 | 5 | 1.487 / 70.4 | element 7 |
| 12 | -202.53 | 0.1 | air |  |
| 13 | 66.67 | 4 | 1.702 / 41.2 | element 8 |
| 14 | 228.83 | 0.1 | air |  |
| 15 | 45.89 | 8 | 1.487 / 70.4 | element 9 |
| 16 | -73.04 | 1.5 | 1.785 / 26.1 | element 10 |
| 17 | 180.77 | 3.43 | air |  |
| 18 | infinity | 20.08 | air | stop |
| 19 | 37.07 | 4 | 1.487 / 70.4 | element 11 |
| 20 | 73.88 | 1.8 | 1.575 / 41.5 | element 12 |
| 21 | 31.01 | 1.2 | air |  |
| 22 | 49.17 | 5 | 1.517 / 52.2 | element 13 |
| 23 | -58.36 | 11.66 | air |  |
| 24 | -27.51 | 1.8 | 1.773 / 49.6 | element 14 |
| 25 | 438.24 | 0.1 | air |  |
| 26 | 120.08 | 3.5 | 1.805 / 25.5 | element 15 |
| 27 | -377 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74 | mm | 0.016 | printed | Table I in text.md |
| f_2 | focal length | position 2 | 133.57 | mm | 0.016 | printed | Table I in text.md |
| f_3 | focal length | position 3 | 196.26 | mm | 0.016 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the lenses for a picture of 24 x 36 mm; its half diagonal is 21.6 mm.
- The indexes are printed with three decimals only. The calculated focal lengths differ from the
  printed ones by up to 1.0 percent and the image distances by up to 3.5 mm at the long end. The
  focal lengths of the three groups agree with table IX of the patent.
- The stop is a row of its own here: 3.43 mm behind surface 17.
- The table was read by an AI from the text of the patent and traced before it was taken.
