# Miniature camera lens, 7 elements, 4.633 mm, f/2.4

- lens: US10302920B2/embodiment-6
- source: US10302920B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.633
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 4.633 mm at
f/2.4, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.22024782 | 2.094 | 1.569 / 56.04 | element 1, asphere |
| 2 | 5.493555726 | 11.498 | air | asphere |
| 3 | infinity | 0.2 | air |  |
| 4 | 233.7424655 | 3.249 | 1.904 / 31.32 | element 2, asphere |
| 5 | -6.930187522 | 0.819 | air | asphere |
| 6 | -25.60651117 | 2 | 2.002 / 19.32 | element 3, asphere |
| 7 | 11.67403806 | 0.019 | air | asphere |
| 8 | 13.10878197 | 4.442 | 1.517 / 64.2 | element 4, asphere |
| 9 | -6.045001257 | 0.208 | air | asphere |
| 10 | 11.107377 | 5.728 | 1.517 / 64.2 | element 5, asphere |
| 11 | -10.53708859 | 0.407 | air | asphere |
| 12 | -7.187644648 | 2.006 | 2.002 / 19.32 | element 6, asphere |
| 13 | 39.985766 | 0.331 | air | asphere |
| 14 | infinity | 1.192 | 1.517 / 64.13 | element 7 |
| 15 | infinity | 0.808 | air |  |
| 16 | infinity | -0.016369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.981357E-04 | -1.340481E-06 | 2.87798E-09 | 0 |
| 2 | 0 | 2.761147E-04 | -6.527141E-06 | 6.215075E-07 | 0 |
| 4 | 0 | -2.060557E-03 | -5.808618E-05 | -1.898289E-05 | 0 |
| 5 | 0 | -2.885247E-03 | 1.238428E-04 | -7.844835E-06 | 0 |
| 6 | 0 | -3.808936E-03 | 1.507847E-04 | -1.544533E-06 | 0 |
| 7 | 0 | -1.473213E-03 | 3.64265E-05 | -1.156921E-06 | 0 |
| 8 | 0 | -7.430699E-04 | 3.759547E-05 | -1.738054E-06 | 0 |
| 9 | 0 | 1.146367E-04 | 3.20673E-05 | 3.291454E-07 | 0 |
| 10 | 0 | 1.844509E-04 | 1.923476E-05 | -7.007774E-07 | 0 |
| 11 | 0 | -1.371738E-03 | 3.985607E-05 | -1.359166E-07 | 0 |
| 12 | 0 | -8.251547E-04 | 5.645082E-05 | -1.685789E-07 | 0 |
| 13 | 0 | -4.385916E-04 | -2.543423E-05 | 9.692976E-07 | -9.32047E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.633 | mm | 0.0185 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number and the field were added in the second check from the text of the patent.
