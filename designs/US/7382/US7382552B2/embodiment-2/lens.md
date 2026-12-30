# Zoom lens, 6 elements, 74.7 mm

- lens: US7382552B2/embodiment-2
- source: US7382552B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 74.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 6 elements and
one aspheric surface. The focal length is 74.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.8622 | 4.4467 | 1.676808 / 40.9032 | element 1 |
| 2 | -708.8428 | 0.5862 | air |  |
| 3 | 35.4807 | 3.1865 | 1.709598 / 29.6932 | element 2 |
| 4 | 25.1107 | 8.9516 | air |  |
| 5 | -20.0291 | 6.3603 | 1.75163 / 31.3834 | element 3 |
| 6 | 1734.7302 | 2.4873 | air |  |
| 7 | -432.9913 | 8.7024 | 1.565048 / 63.5961 | element 4 |
| 8 | -35.7122 | 0.1 | air |  |
| 9 | -78.9883 | 8.6282 | 1.48749 / 70.4058 | element 5 |
| 10 | -32.4309 | 0.9779 | air |  |
| 11 | 179.6767 | 5.6195 | 1.602739 / 61.267 | element 6 |
| 12 | -151.5641 | 77.5306 | air | asphere |
| 13 | infinity | 240 | air | stop |
| 14 | -240 | -240.015957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.5239E-07 | 1.94218E-11 | 2.1561E-13 | -1.7571E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.7 | mm | 0.299 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 4, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
