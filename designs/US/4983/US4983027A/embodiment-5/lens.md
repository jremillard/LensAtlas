# Zoom lens, 11 elements, 36.2 to 97.8 mm, f/5 to 8.2

- lens: US4983027A/embodiment-5
- source: US4983027A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 97.8
- f_number: 5 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 97.8 mm at f/5 to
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
| 1 | 36.2 | 5 | not given | 1.957 | 11.689 | 8.226465 |
| 2 | 61.6 | 7.5 | not given | 6.197 | 6.812 | 25.59439 |
| 3 | 97.8 | 8.2 | not given | 17.256 | 2.473 | 37.95071 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.731 | 1.468 | 1.84666 / 23.83 |  |
| 2 | 29.634 | 2.739 | 1.5168 / 64.2 |  |
| 3 | 106.602 | 0.147 | air |  |
| 4 | 18.234 | 3.131 | 1.5168 / 64.2 |  |
| 5 | 48.477 | d5 | air |  |
| 6 | -32.251 | 0.978 | 1.7725 / 49.77 |  |
| 7 | 11.332 | 0.106 | air |  |
| 8 | 10.786 | 1.5 | 1.80518 / 25.43 |  |
| 9 | 72.603 | 3.424 | air |  |
| 10 | 58.89 | 1.468 | 1.4914 / 57.83 | asphere |
| 11 | -28.157 | 0.202 | air |  |
| 12 | -17.479 | 0.978 | 1.84666 / 23.83 |  |
| 13 | 31.057 | 0.109 | air |  |
| 14 | 22.854 | 3 | 1.72 / 43.9 |  |
| 15 | -10.222 | d15 | air |  |
| 16 | -21.413 | 1.957 | 1.5834 / 30.23 | asphere |
| 17 | -26.383 | 1.957 | air |  |
| 18 | -14.298 | 1.174 | 1.7725 / 49.77 |  |
| 19 | 35.842 | 3.4 | 1.80518 / 25.43 |  |
| 20 | -196.693 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.748E-04 | -2.7472E-06 | -1.2555E-07 | 5.578E-11 | 4.1099E-12 |
| 16 | 0 | 6.9067E-05 | -3.6197E-07 | 3.6949E-09 | -2.9251E-11 | -8.9148E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 5 in text.md |
| f_2 | focal length | position 2 | 61.6 | mm | 0.246 | printed | table of embodiment 5 in text.md |
| f_3 | focal length | position 3 | 97.8 | mm | 0.391 | printed | table of embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (41.385, 40.748, 47.468 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
