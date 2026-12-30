# Zoom lens, 15 elements, 25.5 to 125 mm, f/3.3 to 4.6

- lens: US4299454A/table-ii
- source: US4299454A
- example: TABLE II in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 25.5 to 125
- f_number: 3.3 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Wide angle to long focus zoom lens". It has 15
elements with spherical surfaces only. The focal length is 25.5 to 125 mm at f/3.3 to 4.6. The table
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
| 1 | 25.5 | 3.3 | 1.2 | 20.61 | 6.71 | 19.73 | 38.95896 |
| 2 | 40 | 4.35 | 7.76 | 16.97 | 0.5 | 10.93 | 50.98713 |
| 3 | 85 | 4.1 | 25.12 | 4.38 | 4.88 | 0.5 | 52.09399 |
| 4 | 125 | 4.6 | 29.66 | 1.7 | 0.5 | 0.5 | 54.86359 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.9987 | 3 | 1.847 / 23.8 | element 1 |
| 2 | 49.6058 | 1.768 | air |  |
| 3 | 51.2413 | 11.7 | 1.743 / 49.2 | element 2 |
| 4 | -323.9418 | 0.15 | air |  |
| 5 | 37.4951 | 6 | 1.806 / 40.7 | element 3 |
| 6 | 70.1003 | d6 | air |  |
| 7 | 118.442 | 2 | 1.85 / 32.2 | element 4 |
| 8 | 13.2349 | 6.735 | air |  |
| 9 | -49.699 | 2 | 1.835 / 43 | element 5 |
| 10 | 42.7192 | 0.1 | air |  |
| 11 | 24.7201 | 7.641 | 1.689 / 31.2 | element 6 |
| 12 | -13.4465 | 2 | 1.713 / 53.9 | element 7 |
| 13 | -223.5334 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 47.1016 | 1.5 | 1.847 / 23.8 | element 8 |
| 16 | 25.6722 | 1.409 | air |  |
| 17 | 31.459 | 4.3 | 1.762 / 40.3 | element 9 |
| 18 | -100.8025 | d18 | air |  |
| 19 | 40.3475 | 2 | 1.847 / 23.8 | element 10 |
| 20 | 25.3014 | 7 | 1.589 / 41 | element 11 |
| 21 | -95.347 | 0.15 | air |  |
| 22 | 59.529 | 2.5 | 1.835 / 43 | element 12 |
| 23 | 20.2397 | 6.1 | 1.488 / 70.4 | element 13 |
| 24 | -564.7725 | 7.154 | air |  |
| 25 | 220.4092 | 2.5 | 1.85 / 32.2 | element 14 |
| 26 | 28.9627 | 6.1 | 1.488 / 70.4 | element 15 |
| 27 | -83.7917 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.43 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.68 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 85 | mm | 1.45 | printed | TABLE II in text.md |
| f_4 | focal length | position 4 | 125 | mm | 2.12 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The line for the surfaces S10 to S17 in the table names the spaces twice, in brackets and without.
  The text says that Z3 lies between the diaphragm and the third group.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
