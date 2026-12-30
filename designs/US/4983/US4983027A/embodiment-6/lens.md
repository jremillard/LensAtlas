# Zoom lens, 12 elements, 36.2 to 100 mm, f/4.5 to 8.2

- lens: US4983027A/embodiment-6
- source: US4983027A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 100
- f_number: 4.5 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 12 elements with 2 aspheric surfaces. The focal length is 36.2 to 100 mm at f/4.5 to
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

| position | focal length | F-number | half field (deg) | d5 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.5 | not given | 2 | 13.047 | 1.5 | 4.463686 |
| 2 | 60 | 6.4 | not given | 7.973 | 7.441 | 16.105 | 4.461616 |
| 3 | 100 | 8.2 | not given | 15.882 | 2.511 | 34.536 | 4.45619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.643 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 27.405 | 2.7 | 1.5168 / 64.2 |  |
| 3 | 107.344 | 0.15 | air |  |
| 4 | 18.089 | 2.8 | 1.5168 / 64.2 |  |
| 5 | 48.311 | d5 | air |  |
| 6 | -54.43 | 1.1 | 1.7725 / 49.77 |  |
| 7 | 10.997 | 0.423 | air |  |
| 8 | 11.229 | 1.8 | 1.84666 / 23.83 |  |
| 9 | 31.493 | 3 | air |  |
| 10 | 56.22 | 1.6 | 1.4914 / 57.82 | asphere |
| 11 | -28.453 | 1.41 | air |  |
| 12 | -30.244 | 1 | 1.80518 / 25.43 |  |
| 13 | 26.312 | 0.243 | air |  |
| 14 | 23.561 | 3.7 | 1.671 / 51.73 |  |
| 15 | -11.582 | d15 | air |  |
| 16 | -20.04 | 2.5 | 1.4914 / 57.82 | asphere |
| 17 | -17.273 | 1.95 | air |  |
| 18 | -12.516 | 1.5 | 1.7545 / 51.57 |  |
| 19 | 76.205 | 2.5 | 1.84666 / 23.83 |  |
| 20 | -195.079 | d20 | air |  |
| 21 | -309.388 | 2 | 1.5168 / 64.2 |  |
| 22 | -772.588 | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.5901E-04 | 1.3633E-06 | -1.4519E-07 | -8.3209E-11 | 3.0009E-12 |
| 16 | 0 | 7.518E-05 | 4.0478E-07 | -1.267E-08 | 1.8149E-10 | -9.2009E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 6 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens stands still; it belongs to no moving unit.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (48.423, 63.395, 84.805 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
