# Zoom lens, 15 elements, 25.5 to 125 mm, f/3.3 to 4.3

- lens: US4299454A/table-iv
- source: US4299454A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 125
- f_number: 3.3 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Wide angle to long focus zoom lens". It has 15
elements with spherical surfaces only. The focal length is 25.5 to 125 mm at f/3.3 to 4.3. The table
gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d14 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.3 | 1.21 | 29.85 | 3.63 | 13.92 | 38.37375 |
| 2 | 40 | 3.9 | 8.7 | 22.03 | 0.5 | 6.6 | 48.7246 |
| 3 | 85 | 3.44 | 26.4 | 4.89 | 6.98 | 0.03 | 48.2474 |
| 4 | 125 | 4.3 | 29.6 | 1.7 | 0.5 | 0.5 | 54.00705 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 414.835 | 3.5 | 1.847 / 23.8 | element 1 |
| 2 | 50.369 | 1.768 | air |  |
| 3 | 52.721 | 11.7 | 1.743 / 49.2 | element 2 |
| 4 | -203.797 | 0.15 | air |  |
| 5 | 41.688 | 6 | 1.806 / 40.7 | element 3 |
| 6 | 103.13 | d6 | air |  |
| 7 | 302.316 | 2 | 1.85 / 32.2 | element 4 |
| 8 | 14.793 | 8.4 | air |  |
| 9 | -64.865 | 2 | 1.84 / 42.8 | element 5 |
| 10 | 44.117 | 0.1 | air |  |
| 11 | 28.093 | 7.7 | 1.739 / 28.3 | element 6 |
| 12 | -19.503 | 2 | 1.651 / 59 | element 7 |
| 13 | 349.48 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 42.981 | 1.2 | 1.847 / 23.8 | element 8 |
| 16 | 26.354 | 1.858 | air |  |
| 17 | 31.399 | 3.3 | 1.79 / 41.4 | element 9 |
| 18 | -199.096 | d18 | air |  |
| 19 | 38.676 | 2 | 1.862 / 23.3 | element 10 |
| 20 | 20.56 | 4.5 | 1.547 / 27.8 | element 11 |
| 21 | -128.19 | 8.039 | air |  |
| 22 | 70.468 | 2.5 | 1.619 / 20.3 | element 12 |
| 23 | 25.194 | 6.1 | 1.488 / 70.3 | element 13 |
| 24 | -132.809 | 1.984 | air |  |
| 25 | 2798.444 | 2.5 | 1.863 / 37.4 | element 14 |
| 26 | 21.735 | 6.1 | 1.482 / 71.2 | element 15 |
| 27 | -70.988 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.43 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.68 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.45 | printed | TABLE IV in text.md |
| f_4 | focal length | position 4 | 125 | mm | 2.12 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of S18 is printed as 28.676. Used here: 38.676. The printed power of the last group,
  .0099, needs it, and all four focal lengths then fit within 1.6 %; with 28.676 they are 36 to 42 %
  off.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
