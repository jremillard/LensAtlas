# Zoom lens, 7 elements, 70 to 145 mm, f/4

- lens: US4304466A/table-v
- source: US4304466A
- example: TABLE V in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 70 to 145
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 7 elements with spherical
surfaces only. The focal length is 70 to 145 mm at f/4. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d15 |
|---|---|---|---|---|
| 1 | 70 | 4 | 65.56 | 45.60413 |
| 2 | 145 | 4 | 0.5 | 80.46602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.562 | 2.29 | 1.847 / 23.8 | element 1 |
| 2 | -67.559 | 3.72 | air |  |
| 3 | -64.829 | 2.15 | 1.697 / 55.5 | element 2 |
| 4 | 2317.622 | d4 | air |  |
| 5 | 70.843 | 4.26 | 1.518 / 59 | element 3 |
| 6 | -258.148 | 0.5 | air |  |
| 7 | 48.02 | 3.9 | 1.517 / 64.2 | element 4 |
| 8 | 204.877 | 3.35 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 37.433 | 9.23 | 1.583 / 46.4 | element 5 |
| 11 | 200.054 | 1.09 | air |  |
| 12 | 639.684 | 12 | 1.847 / 23.8 | element 6 |
| 13 | 23.1 | 21.78 | air |  |
| 14 | 56.09 | 2.23 | 1.847 / 23.8 | element 7 |
| 15 | 138.502 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 3.15 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 145 | mm | 6.52 | printed | TABLE V in text.md |
| f_front | focal length of the first group |  | -140.25 | mm | 0.5 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says "70 to 145". The table gives 73.0 and 145.0; the second group is 68.1 instead of the
  printed 70.13. The aperture is not printed; F/4 is used as in the other tables.
- The surface numbers of the file are one higher behind the diaphragm, which has a row of its own
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
