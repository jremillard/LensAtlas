# Zoom lens, 11 elements, 36.2 to 97.8 mm, f/5.1 to 8.2

- lens: US4983027A/embodiment-9
- source: US4983027A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 97.8
- f_number: 5.1 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Co., Ltd. from the patent "Compact zoom lens system with a high zoom
ratio". It has 11 elements with 1 aspheric surface. The focal length is 36.2 to 97.8 mm at f/5.1 to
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
| 1 | 36.2 | 5.1 | not given | 1.957 | 16.143 | 7.66333 |
| 2 | 61.6 | 8.2 | not given | 5.071 | 8.964 | 29.83549 |
| 3 | 97.8 | 8.2 | not given | 19.324 | 2.473 | 41.87628 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.525 | 1.468 | 1.84666 / 23.83 |  |
| 2 | 37.707 | 2.739 | 1.51823 / 58.96 |  |
| 3 | -532.388 | 0.147 | air |  |
| 4 | 19.235 | 3.131 | 1.51823 / 58.96 |  |
| 5 | 59.524 | d5 | air |  |
| 6 | -27.735 | 0.978 | 1.7545 / 51.57 |  |
| 7 | 10.726 | 0.174 | air |  |
| 8 | 11.414 | 1.5 | 1.84666 / 23.83 |  |
| 9 | 46.568 | 3.424 | air |  |
| 10 | 35.498 | 1.468 | 1.4914 / 57.82 | asphere |
| 11 | -27.311 | 0.17 | air |  |
| 12 | -17.618 | 0.978 | 1.84666 / 23.83 |  |
| 13 | 48.023 | 0.032 | air |  |
| 14 | 30.722 | 3 | 1.72 / 43.9 |  |
| 15 | -11.079 | d15 | air |  |
| 16 | -37.45 | 1.957 | 1.5834 / 30.23 |  |
| 17 | -78.296 | 1.957 | air |  |
| 18 | -21.511 | 1.174 | 1.7725 / 49.77 |  |
| 19 | 28.553 | 3.4 | 1.80741 / 31.59 |  |
| 20 | -292.907 | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.2872E-04 | 8.7387E-08 | -1.1491E-07 | 1.1307E-10 | 4.5618E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of embodiment 9 in text.md |
| f_2 | focal length | position 2 | 61.6 | mm | 0.246 | printed | table of embodiment 9 in text.md |
| f_3 | focal length | position 3 | 97.8 | mm | 0.391 | printed | table of embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspherical terms gives the terms of surface 10 under embodiment 10 and those of
  surface 16 under embodiment 9. They are exchanged: the lens table of embodiment 9 marks surface
  10, and embodiment 10 has the lens of polycarbonate (1.5834) at surface 16. Exchanged, the spot of
  this lens on the axis is 0.01 mm instead of 0.4 to 0.6 mm.
- The table does not name the stop. The text puts the diaphragm at the front or the rear end of the
  second lens unit (surfaces 6 to 15); with the rear end the picture is sharpest.
- The printed lengths of the lens at the three positions (45.797, 41.732, 49.494 mm) are the sums of
  the spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
