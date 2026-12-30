# Zoom lens, 11 elements, 36.2 to 97.8 mm, f/4.5 to 8.2

- lens: US4983027A/embodiment-7
- source: US4983027A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 97.8
- f_number: 4.5 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 97.8 mm at f/4.5 to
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
| 1 | 36.2 | 4.5 | not given | 2 | 14.849 | 8.531114 |
| 2 | 60 | 6.1 | not given | 8.885 | 7.964 | 24.37396 |
| 3 | 97.8 | 8.2 | not given | 14.083 | 2.766 | 47.75199 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.455 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 27.773 | 2.7 | 1.5168 / 64.2 |  |
| 3 | 82.0356 | 0.15 | air |  |
| 4 | 17.229 | 3 | 1.5168 / 64.2 |  |
| 5 | 55.195 | d5 | air |  |
| 6 | -50.145 | 1.1 | 1.7725 / 49.77 |  |
| 7 | 10.885 | 0.594 | air |  |
| 8 | 11.355 | 1.8 | 1.84666 / 23.83 |  |
| 9 | 29.444 | 1 | air |  |
| 10 | 88.7 | 1.6 | 1.4914 / 57.82 | asphere |
| 11 | -29.261 | 0.666 | air |  |
| 12 | -30.017 | 1 | 1.80518 / 25.43 |  |
| 13 | 24.395 | 1.391 | air |  |
| 14 | 28.165 | 2.7 | 1.671 / 51.73 |  |
| 15 | -10.626 | d15 | air |  |
| 16 | -45.79 | 2.5 | 1.4914 / 57.82 | asphere |
| 17 | -24.336 | 1.932 | air |  |
| 18 | -13.83 | 1.5 | 1.7545 / 51.57 |  |
| 19 | 63.287 | 2.5 | 1.84666 / 23.83 |  |
| 20 | -5498.128 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.6797E-04 | 6.5573E-08 | -1.4327E-07 | -6.9498E-11 | 3.0588E-12 |
| 16 | 0 | 5.5671E-05 | 6.7461E-08 | -1.336E-08 | 2.05E-10 | -1.0217E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 7 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 7 in text.md |
| f_3 | focal length | position 3 | 97.8 | mm | 0.391 | printed | table of embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 5 at the tele end is printed 4.083. With 14.083 the length of the lens
  is the printed one (44.482) and the focal length is right (137.8 as printed).
- The sign of A8 of surface 16 was corrected. It is printed 0.1336 x 10^-7; embodiments 1, 2, 3 and
  6 have about -0.13 x 10^-7. With the minus sign the spot over the picture is four times smaller.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (44.482, 44.481, 44.482 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
