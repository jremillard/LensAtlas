# Zoom lens, 11 elements, 36.2 to 100 mm, f/4.4 to 8.2

- lens: US4983027A/embodiment-3
- source: US4983027A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 100
- f_number: 4.4 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 2 aspheric surfaces. The focal length is 36.2 to 100 mm at f/4.4 to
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
| 1 | 36.2 | 4.4 | not given | 2 | 14.846 | 7.426596 |
| 2 | 60 | 6 | not given | 8.846 | 8 | 21.92279 |
| 3 | 100 | 8.2 | not given | 14.47 | 2.376 | 43.90575 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.413 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 28.547 | 2.7 | 1.5168 / 64.2 |  |
| 3 | 117.067 | 0.15 | air |  |
| 4 | 17.509 | 2.8 | 1.5168 / 64.2 |  |
| 5 | 53.444 | d5 | air |  |
| 6 | -51.746 | 1.1 | 1.7725 / 49.77 |  |
| 7 | 10.906 | 0.529 | air |  |
| 8 | 11.333 | 1.8 | 1.84666 / 23.83 |  |
| 9 | 29.859 | 3 | air |  |
| 10 | 65.716 | 1.6 | 1.4914 / 57.82 | asphere |
| 11 | -28.678 | 0.74 | air |  |
| 12 | -30.247 | 1 | 1.80518 / 25.43 |  |
| 13 | 26.325 | 0.8 | air |  |
| 14 | 25.151 | 3.7 | 1.6783 / 48.97 |  |
| 15 | -12.053 | d15 | air |  |
| 16 | -29.707 | 2.5 | 1.4914 / 57.82 | asphere |
| 17 | -19.405 | 1.936 | air |  |
| 18 | -12.928 | 1.5 | 1.781 / 44.55 |  |
| 19 | 67.044 | 2.5 | 1.8466 / 23.83 |  |
| 20 | -179.717 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.648E-04 | 1.5451E-06 | -1.4177E-07 | -6.9351E-11 | 3.0671E-12 |
| 16 | 0 | 6.6667E-05 | 3.7242E-07 | -1.3112E-08 | 1.6514E-10 | -7.1339E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of embodiment 3 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (46.701, 46.701, 46.701 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
