# Zoom lens, 11 elements, 29.4 to 100 mm, f/4.12 to 8

- lens: US4983027A/embodiment-13
- source: US4983027A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.4 to 100
- f_number: 4.12 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 29.4 to 100 mm at f/4.12 to
8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/8
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 |
|---|---|---|---|---|---|---|
| 1 | 29.4 | 4.12 | not given | 1.7 | 12.992 | 6.012385 |
| 2 | 53 | not given | not given | 10.283 | 7.292 | 20.71848 |
| 3 | 100 | 8 | not given | 22.758 | 2.1 | 38.92593 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.641 | 1.2 | 1.84666 / 23.83 |  |
| 2 | 35.698 | 2.7 | 1.5168 / 64.2 |  |
| 3 | -316.395 | 0.12 | air |  |
| 4 | 19.249 | 2.3 | 1.51823 / 58.96 |  |
| 5 | 33.351 | d5 | air |  |
| 6 | -45.214 | 1 | 1.7725 / 49.77 |  |
| 7 | 11.186 | 0.325 | air |  |
| 8 | 11.162 | 1.8 | 1.8335 / 21 |  |
| 9 | 25.964 | 2.5 | air |  |
| 10 | 734.263 | 1.3 | 1.4914 / 57.82 | asphere |
| 11 | -21.011 | 1.15 | air |  |
| 12 | -28.986 | 1 | 1.80518 / 25.43 |  |
| 13 | 42.703 | 0.015 | air |  |
| 14 | 27.248 | 4 | 1.6 / 64.38 |  |
| 15 | -8.897 | d15 | air |  |
| 16 | -17.663 | 2 | 1.4914 / 57.82 | asphere |
| 17 | -11.565 | 1.711 | air |  |
| 18 | -9.642 | 1.2 | 1.7545 / 51.57 |  |
| 19 | 55.217 | 2.3 | 1.84666 / 23.83 |  |
| 20 | -145.145 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -5.1015E-04 | -4.0816E-08 | -4.5509E-07 | 8.2539E-10 | 3.575E-11 |
| 16 | 0 | 1.0466E-04 | 1.4044E-07 | 2.1183E-10 | -4.3643E-10 | 3.258E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.4 | mm | 0.118 | printed | table of embodiment 13 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | table of embodiment 13 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle F-number is not printed.
- Look again: toward the edge of the picture this lens is not sharp with the printed aspherical
  terms. One or two terms are probably misprinted (A10 or A12 of surface 10, A10 of surface 16). No
  change is proven, so nothing was changed. The focal lengths do not depend on them.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (41.313, 44.195, 51.48 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
