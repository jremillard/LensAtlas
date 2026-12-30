# Zoom lens, 6 elements, 77.25 to 145 mm, f/3.4 to 4.6

- lens: US4304466A/table-vi
- source: US4304466A
- example: TABLE VI in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 145
- f_number: 3.4 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 6 elements with spherical
surfaces only. The focal length is 77.25 to 145 mm at f/3.4 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 |
|---|---|---|---|---|
| 1 | 77.25 | 3.4 | 62.39 | 67.64578 |
| 2 | 105 | 3.9 | 28.17 | 84.23126 |
| 3 | 145 | 4.6 | 1.88 | 108.1505 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -246.583 | 3 | 1.806 / 40.7 | element 1 |
| 2 | 47.217 | 2.199 | air |  |
| 3 | 49.87 | 4.11 | 1.728 / 28.3 | element 2 |
| 4 | 295.575 | d4 | air |  |
| 5 | 46.962 | 6.376 | 1.658 / 50.9 | element 3 |
| 6 | -299.223 | 0.2 | air |  |
| 7 | 32.687 | 6.539 | 1.72 / 50.3 | element 4 |
| 8 | 98.647 | 4.738 | air |  |
| 9 | infinity | 2.5 | 1.805 / 25.5 | element 5 |
| 10 | 23.887 | 4 | air |  |
| 11 | infinity | 26.177 | air | stop |
| 12 | 91.566 | 3 | 1.603 / 38 | element 6 |
| 13 | -276.325 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.25 | mm | 0.93 | printed | TABLE VI in text.md |
| f_2 | focal length | position 2 | 105 | mm | 1.26 | printed | TABLE VI in text.md |
| f_3 | focal length | position 3 | 145 | mm | 1.74 | printed | TABLE VI in text.md |
| f_front | focal length of the first group |  | -129.48 | mm | 0.5 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
