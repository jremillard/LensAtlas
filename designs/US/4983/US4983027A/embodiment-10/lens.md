# Zoom lens, 11 elements, 37 to 100 mm, f/5.1 to 8.2

- lens: US4983027A/embodiment-10
- source: US4983027A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37 to 100
- f_number: 5.1 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 1 aspheric surface. The focal length is 37 to 100 mm at f/5.1 to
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
| 1 | 37 | 5.1 | not given | 2 | 14.909 | 7.651692 |
| 2 | 63 | 7.6 | not given | 6.951 | 8.239 | 26.82323 |
| 3 | 100 | 8.2 | not given | 18.645 | 2.528 | 41.03619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.17 | 1.5 | 1.84666 / 23.83 |  |
| 2 | 30.506 | 2.8 | 1.5168 / 64.2 |  |
| 3 | 108.846 | 0.15 | air |  |
| 4 | 18.317 | 3.2 | 1.5168 / 64.2 |  |
| 5 | 43.207 | d5 | air |  |
| 6 | -21.905 | 1 | 1.7725 / 49.77 |  |
| 7 | 10.811 | 0.1 | air |  |
| 8 | 12.722 | 1.4 | 1.80518 / 25.43 |  |
| 9 | 412.402 | 3.5 | air |  |
| 10 | 47.403 | 1.5 | 1.51728 / 69.43 |  |
| 11 | -20.724 | 0.197 | air |  |
| 12 | -44.823 | 1 | 1.8335 / 21 |  |
| 13 | 79.857 | 0.15 | air |  |
| 14 | 39.586 | 3.3 | 1.6968 / 56.47 |  |
| 15 | -18.541 | d15 | air |  |
| 16 | -20.383 | 2.3 | 1.5834 / 30.23 | asphere |
| 17 | -17.537 | 2 | air |  |
| 18 | -12.354 | 1.1 | 1.7545 / 51.57 |  |
| 19 | 50.16 | 2.7 | 1.80741 / 31.59 |  |
| 20 | -80.067 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | 4.8419E-05 | -2.097E-07 | 3.5563E-09 | -2.2868E-11 | 2.0713E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37 | mm | 0.148 | printed | table of embodiment 10 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | table of embodiment 10 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | table of embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspherical terms gives the terms of surface 10 under embodiment 10 and those of
  surface 16 under embodiment 9. They are exchanged: the lens table of embodiment 9 marks surface
  10, and embodiment 10 has the lens of polycarbonate (1.5834) at surface 16. Exchanged, the spot of
  this lens on the axis is below 0.01 mm instead of 0.4 to 0.9 mm.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (44.806, 43.087, 49.07 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
