# Zoom lens, 12 elements, 36.2 to 102 mm, f/4.1 to 6.9

- lens: US4983027A/embodiment-11
- source: US4983027A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 102
- f_number: 4.1 to 6.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 12 elements with 1 aspheric surface. The focal length is 36.2 to 102 mm at f/4.1 to
6.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/7
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | not given | 2.9 | 12.425 | 9.100702 |
| 2 | 60 | not given | not given | 9.218 | 6.624 | 25.34821 |
| 3 | 102 | 6.9 | not given | 20.503 | 1.208 | 42.05449 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.175 | 1.2 | 1.84666 / 23.82 |  |
| 2 | 35.211 | 0.7 | air |  |
| 3 | 31.001 | 4.4 | 1.5168 / 64.2 |  |
| 4 | -254.477 | 0.15 | air |  |
| 5 | 33.034 | 2 | 1.5168 / 64.2 |  |
| 6 | 69.592 | d6 | air |  |
| 7 | -24.515 | 2 | 1.7557 / 27.21 |  |
| 8 | -16.555 | 1.1 | 1.7725 / 49.77 |  |
| 9 | 13.88 | 1.566 | air |  |
| 10 | 56.612 | 1.7 | 1.75 / 25.14 |  |
| 11 | -30.29 | 5.322 | air |  |
| 12 | 21.6 | 2.6 | 1.5168 / 64.2 |  |
| 13 | -31.062 | 0.938 | air |  |
| 14 | 75.649 | 1.6 | 1.84666 / 23.82 |  |
| 15 | 16.878 | 0.3 | air |  |
| 16 | 22.445 | 3 | 1.51728 / 69.43 |  |
| 17 | -16.404 | d17 | air |  |
| 18 | -62.637 | 2.9 | 1.5834 / 30.23 | asphere |
| 19 | -25.772 | 3.608 | air |  |
| 20 | -10.929 | 1.3 | 1.7725 / 49.77 |  |
| 21 | 76.447 | 3.6 | 1.67339 / 29.25 |  |
| 22 | -71.748 | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | 7.5563E-05 | -6.7184E-07 | 3.0595E-08 | -3.9646E-10 | 2.2223E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 11 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 11 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | table of embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle F-number is not printed.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 17); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (55.308, 55.819, 61.694 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
