# Zoom lens, 11 elements, 36.2 to 100 mm, f/4.2 to 8.2

- lens: US4983027A/embodiment-2
- source: US4983027A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 100
- f_number: 4.2 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 100 mm at f/4.2 to
8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.2 | not given | 2 | 14.849 | 7.338483 |
| 2 | 60 | 5.8 | not given | 8.293 | 8.556 | 22.26135 |
| 3 | 100 | 8.2 | not given | 13.162 | 3.687 | 45.77866 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.495 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 27.604 | 2.7 | 1.5168 / 64.2 |  |
| 3 | 92.133 | 0.15 | air |  |
| 4 | 17.508 | 2.8 | 1.5168 / 64.2 |  |
| 5 | 52.614 | d5 | air |  |
| 6 | -52.642 | 1.1 | 1.7725 / 49.77 |  |
| 7 | 10.928 | 0.496 | air |  |
| 8 | 11.309 | 1.8 | 1.84666 / 23.83 |  |
| 9 | 30.212 | 3 | air |  |
| 10 | 63.163 | 1.6 | 1.4914 / 57.82 | asphere |
| 11 | -28.565 | 0.911 | air |  |
| 12 | -30.402 | 1 | 1.80518 / 25.43 |  |
| 13 | 26.15 | 0.678 | air |  |
| 14 | 24.828 | 3.7 | 1.671 / 51.73 |  |
| 15 | -11.737 | d15 | air |  |
| 16 | -26.839 | 2.5 | 1.4914 / 57.82 | asphere |
| 17 | -19.399 | 1.94 | air |  |
| 18 | -12.773 | 1.5 | 1.7545 / 51.57 |  |
| 19 | 68.985 | 2.5 | 1.84666 / 23.83 |  |
| 20 | -253.503 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.8476E-04 | 2.1778E-06 | -1.4027E-07 | -6.6607E-11 | 3.0716E-12 |
| 16 | 0 | 7.3338E-05 | 3.1545E-07 | -1.274E-08 | 1.7035E-10 | -7.5925E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 2 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed length of the lens at the wide end, 45.724, is a misprint for 46.724, the sum of the
  table and the length at the other two positions.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The table was read by an AI from the text of the patent and traced before it was taken.
