# Zoom lens, 13 elements, 25.5 to 125 mm, f/3.65

- lens: US4299454A/table-vi
- source: US4299454A
- example: TABLE VI in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 125
- f_number: 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Wide angle to long focus zoom lens". It has 13
elements with spherical surfaces only. The focal length is 25.5 to 125 mm at f/3.65. The table gives
4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 25.5 | 3.65 | 0.5 | 30.83 | 4.37 | 17.6 | 38.82036 |
| 2 | 40.1 | 3.65 | 8.94 | 22.56 | 0 | 11.67 | 48.98167 |
| 3 | 85 | 3.65 | 25.93 | 5.72 | 3.95 | 1.33 | 55.25431 |
| 4 | 125 | 3.65 | 30.7 | 0.78 | 0.15 | 0.4 | 60.47724 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 272.365 | 3.5 | 1.762 / 27.3 | element 1 |
| 2 | 49.902 | 9.7 | 1.673 / 51.4 | element 2 |
| 3 | -348.735 | 0.15 | air |  |
| 4 | 41.575 | 6 | 1.806 / 40.7 | element 3 |
| 5 | 88.688 | d5 | air |  |
| 6 | 119.038 | 2 | 1.857 / 32 | element 4 |
| 7 | 15.309 | 8.4 | air |  |
| 8 | -59.323 | 2 | 1.84 / 42.8 | element 5 |
| 9 | 85.381 | 0.07 | air |  |
| 10 | 31.319 | 7.7 | 1.762 / 27.3 | element 6 |
| 11 | -25.034 | 2 | 1.697 / 55.5 | element 7 |
| 12 | 110.053 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 54.083 | 1.2 | 1.847 / 23.8 | element 8 |
| 15 | 27.576 | 0.43 | air |  |
| 16 | 29.89 | 3.3 | 1.806 / 40.7 | element 9 |
| 17 | -163.62 | d17 | air |  |
| 18 | 47.088 | 2 | 1.847 / 23.8 | element 10 |
| 19 | 20.204 | 4.5 | 1.65 / 39.3 | element 11 |
| 20 | -192.57 | 14.66 | air |  |
| 21 | 253.894 | 2.49 | 1.79 / 43.7 | element 12 |
| 22 | 25.299 | 6.1 | 1.488 / 70.4 | element 13 |
| 23 | -47.35 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.43 | printed | TABLE VI in text.md |
| f_2 | focal length | position 2 | 40.1 | mm | 0.68 | printed | TABLE VI in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.45 | printed | TABLE VI in text.md |
| f_4 | focal length | position 4 | 125 | mm | 2.12 | printed | TABLE VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
