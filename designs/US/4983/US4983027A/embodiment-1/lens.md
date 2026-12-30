# Zoom lens, 11 elements, 36.2 to 100 mm, f/4.6 to 8.2

- lens: US4983027A/embodiment-1
- source: US4983027A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 100
- f_number: 4.6 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 100 mm at f/4.6 to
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
| 1 | 36.2 | 4.6 | not given | 2 | 13.396 | 7.226926 |
| 2 | 60 | 6.5 | not given | 8.063 | 7.614 | 22.01298 |
| 3 | 100 | 8.2 | not given | 16.062 | 2.511 | 40.62275 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.881 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 27.384 | 2.7 | 1.5168 / 64.2 |  |
| 3 | 110.966 | 0.15 | air |  |
| 4 | 18.135 | 2.8 | 1.5168 / 64.2 |  |
| 5 | 48.373 | d5 | air |  |
| 6 | -54.486 | 1.1 | 1.7725 / 49.77 |  |
| 7 | 10.994 | 0.423 | air |  |
| 8 | 11.23 | 1.8 | 1.84666 / 23.83 |  |
| 9 | 31.443 | 3 | air |  |
| 10 | 55.293 | 1.6 | 1.4914 / 57.82 | asphere |
| 11 | -28.507 | 1.446 | air |  |
| 12 | -30.403 | 1 | 1.80518 / 25.43 |  |
| 13 | 26.093 | 0.296 | air |  |
| 14 | 24.091 | 3.7 | 1.671 / 51.73 |  |
| 15 | -11.62 | d15 | air |  |
| 16 | -20.457 | 2.5 | 1.4914 / 57.82 | asphere |
| 17 | -17.75 | 1.95 | air |  |
| 18 | -12.665 | 1.5 | 1.7545 / 51.57 |  |
| 19 | 75.931 | 2.5 | 1.84666 / 23.83 |  |
| 20 | -170.741 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.5261E-04 | 1.3264E-06 | -1.4389E-07 | -7.782E-11 | 3.0283E-12 |
| 16 | 0 | 7.3124E-05 | 4.6162E-07 | -1.325E-08 | 1.7648E-10 | -8.2995E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 1 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two signs of the aspherical terms were corrected. A4 of surface 16 is printed -0.73124E-04 and A12
  of surface 10 is printed -0.30283E-11. Embodiments 2, 3 and 6, nearly the same lens, have
  +0.73E-04, +0.67E-04, +0.75E-04 and three times +0.30E-11. With the plus signs the spot over the
  picture is three times smaller.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (45.36, 45.642, 48.538 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
