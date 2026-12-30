# Zoom lens, 13 elements, 36.2 to 130.5 mm, f/4.57 to 7.45

- lens: US4983027A/embodiment-12
- source: US4983027A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 130.5
- f_number: 4.57 to 7.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 13 elements with 2 aspheric surfaces. The focal length is 36.2 to 130.5 mm at f/4.57
to 7.45. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d19 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.57 | not given | 2.5 | 17.338 | 8.718391 |
| 2 | 70 | not given | not given | 12.828 | 9.335 | 28.71902 |
| 3 | 130.5 | 7.45 | not given | 25.425 | 1.911 | 47.13331 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.293 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 43.567 | 0.699 | air |  |
| 3 | 51.667 | 3.8 | 1.5168 / 64.2 |  |
| 4 | -101.16 | 0.15 | air |  |
| 5 | 23.493 | 3.5 | 1.5168 / 64.2 |  |
| 6 | 47.853 | d6 | air |  |
| 7 | -419.822 | 1.35 | 1.67339 / 29.25 |  |
| 8 | -13.514 | 1.082 | 1.7545 / 51.57 |  |
| 9 | 9.07 | 1.936 | air |  |
| 10 | 13.712 | 1.43 | 1.75 / 25.14 |  |
| 11 | 42.955 | 4.316 | air |  |
| 12 | 368.362 | 1.961 | 1.4914 / 57.82 | asphere |
| 13 | -20.832 | 0.595 | air |  |
| 14 | -44.498 | 1 | 1.84666 / 23.83 |  |
| 15 | 22.38 | 1.007 | air |  |
| 16 | 28.282 | 1.8 | 1.5168 / 64.2 |  |
| 17 | -28.614 | 0.1 | air |  |
| 18 | -311.955 | 2.2 | 1.5168 / 64.2 |  |
| 19 | -10.936 | d19 | air |  |
| 20 | -46.401 | 2.7 | 1.4914 / 57.82 | asphere |
| 21 | -21.276 | 3.541 | air |  |
| 22 | -11.681 | 1.3 | 1.7725 / 49.77 |  |
| 23 | 35.714 | 4 | 1.75 / 25.14 |  |
| 24 | -89.859 | d24 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -1.6191E-04 | -5.3868E-07 | -2.3356E-08 | 1.8726E-11 | 1.4335E-12 |
| 20 | 0 | 6.294E-05 | 1.2447E-07 | 3.9834E-10 | -9.9231E-12 | 2.3279E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 12 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | table of embodiment 12 in text.md |
| f_3 | focal length | position 3 | 130.5 | mm | 0.522 | printed | table of embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle F-number is not printed.
- Two misprints corrected with the printed lengths of the lens (59.806, 62.131 and 67.304): space 4
  is printed 0.0150 and given as 0.15, space 6 at the middle position is printed 2.828 and given as
  12.828. The middle focal length is then 69.99 (printed 70.0) instead of 74.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 19); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (59.806, 62.131, 67.304 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
