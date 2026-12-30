# Zoom lens, 11 elements, 37 to 100 mm, f/4.9 to 8.2

- lens: US4983027A/embodiment-4
- source: US4983027A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37 to 100
- f_number: 4.9 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 37 to 100 mm at f/4.9 to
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
| 1 | 37 | 4.9 | not given | 2 | 12.097 | 8.25835 |
| 2 | 63 | 7.2 | not given | 7.243 | 6.938 | 24.91298 |
| 3 | 100 | 8.2 | not given | 17.256 | 2.528 | 38.82564 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.94 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 30.29 | 2.8 | 1.5168 / 64.2 |  |
| 3 | 107.036 | 0.15 | air |  |
| 4 | 18.588 | 3.2 | 1.5168 / 64.2 |  |
| 5 | 49.76 | d5 | air |  |
| 6 | -36.036 | 1 | 1.7725 / 49.77 |  |
| 7 | 11.996 | 0.103 | air |  |
| 8 | 11.391 | 1.4 | 1.80518 / 25.43 |  |
| 9 | 79.932 | 3.5 | air |  |
| 10 | 56.57 | 1.5 | 1.4914 / 57.82 | asphere |
| 11 | -28.758 | 0.204 | air |  |
| 12 | -17.752 | 1 | 1.84666 / 23.83 |  |
| 13 | 30.917 | 0.106 | air |  |
| 14 | 23.479 | 3.3 | 1.7106 / 43.25 |  |
| 15 | -10.53 | d15 | air |  |
| 16 | -18.618 | 2.3 | 1.5834 / 30.23 | asphere |
| 17 | -19.528 | 2 | air |  |
| 18 | -13.064 | 1.1 | 1.7545 / 51.57 |  |
| 19 | 52.432 | 2.7 | 1.80518 / 25.43 |  |
| 20 | -167.185 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.2792E-04 | -2.1904E-06 | -1.0602E-07 | 5.1049E-11 | 3.2546E-12 |
| 16 | 0 | 7.3134E-05 | -1.7739E-07 | 4.8737E-09 | -4.4751E-11 | 1.7248E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37 | mm | 0.148 | printed | table of embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | table of embodiment 4 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 16 is printed 0.48737 x 10^-6. With 10^-8 the picture is sharp,
  with 10^-6 no picture is formed at the edge. Embodiment 5, a similar lens, has 0.37 x 10^-8.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (41.959, 42.044, 47.646 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
