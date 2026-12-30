# Zoom lens, 11 elements, 36.2 to 97.8 mm, f/4.3 to 8.2

- lens: US4983027A/embodiment-8
- source: US4983027A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 97.8
- f_number: 4.3 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 97.8 mm at f/4.3 to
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
| 1 | 36.2 | 4.3 | not given | 3.913 | 13.284 | 8.252145 |
| 2 | 61.6 | 6 | not given | 10.411 | 6.786 | 24.70427 |
| 3 | 97.8 | 8.2 | not given | 14.787 | 2.41 | 46.53158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.788 | 1.468 | 1.84666 / 23.83 |  |
| 2 | 32.095 | 2.739 | 1.5168 / 64.2 |  |
| 3 | 84.928 | 0.147 | air |  |
| 4 | 17.407 | 3.131 | 1.5168 / 64.2 |  |
| 5 | 54.772 | d5 | air |  |
| 6 | -30.314 | 0.981 | 1.7545 / 51.57 |  |
| 7 | 11.162 | 1.029 | air |  |
| 8 | 11.971 | 1.5 | 1.84666 / 23.83 |  |
| 9 | 28.636 | 1.352 | air |  |
| 10 | 148.011 | 1.468 | 1.4914 / 57.82 | asphere |
| 11 | -23.895 | 0.561 | air |  |
| 12 | -32.446 | 0.978 | 1.84666 / 23.83 |  |
| 13 | 53.706 | 1.163 | air |  |
| 14 | 43.785 | 2.5 | 1.67 / 57.07 |  |
| 15 | -10.737 | d15 | air |  |
| 16 | -49.526 | 2.2 | 1.5834 / 30.23 | asphere |
| 17 | -39.566 | 3 | air |  |
| 18 | -14.792 | 1.174 | 1.781 / 44.55 |  |
| 19 | 76.905 | 3.4 | 1.80518 / 25.43 |  |
| 20 | -241.538 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.7035E-04 | 6.8474E-07 | -1.3033E-07 | 2.0092E-10 | 9.6592E-13 |
| 16 | 0 | 4.5722E-05 | 6.0189E-08 | -3.0351E-09 | 6.8773E-11 | -4.2398E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 8 in text.md |
| f_2 | focal length | position 2 | 61.6 | mm | 0.246 | printed | table of embodiment 8 in text.md |
| f_3 | focal length | position 3 | 97.8 | mm | 0.391 | printed | table of embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (45.988, 45.988, 45.988 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
