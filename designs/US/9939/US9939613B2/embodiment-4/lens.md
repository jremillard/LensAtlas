# Miniature camera lens, 5 elements, 2.558 mm, f/2.9

- lens: US9939613B2/embodiment-4
- source: US9939613B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.558
- f_number: 2.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Single focal length lens system, camera, and automobile". It has 5 elements and 7 aspheric
surfaces. The focal length is 2.558 mm at f/2.9, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.9222 | 0.6 | 1.72916 / 54.7 | element 1 |
| 2 | 6.705 | 2.7 | air |  |
| 3 | -835.481 | 0.84 | 1.5346 / 56.3 | element 2, asphere |
| 4 | 2.6692 | 2.81 | air | asphere |
| 5 | 11.0997 | 3.09 | 1.6345 / 23.9 | element 3, asphere |
| 6 | -8.8365 | 0.45 | air | asphere |
| 7 | infinity | 0.06 | air | stop |
| 8 | 4.6888 | 2.1555 | 1.68893 / 31.2 | element 4, asphere |
| 9 | 1.1645 | 2.9075 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -3.9511 | 4.2156 | air | asphere |
| 11 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1000 | 4.07645E-04 | -3.7826E-07 | -9.85094E-08 | -1.33542E-08 | -8.45609E-10 | -7.49711E-12 | -6.2543E-13 |
| 4 | -0.825858 | 2.57983E-05 | 2.23395E-04 | 5.79271E-06 | 3.72598E-06 | 7.21702E-09 | 0 | 0 |
| 5 | -33.9245 | 1.38898E-03 | 1.2468E-04 | -1.56215E-06 | 4.29395E-06 | 2.45888E-07 | 0 | 0 |
| 6 | 1.10394 | -8.14425E-04 | 9.44115E-04 | -3.93687E-05 | 2.93378E-06 | 5.03951E-08 | -3.34428E-07 | 5.75048E-07 |
| 8 | -2.5727 | -9.82327E-04 | 7.72242E-04 | 1.89571E-04 | -2.55084E-04 | 1.39069E-04 | 6.11709E-05 | -4.97849E-05 |
| 9 | -0.939432 | -7.58456E-03 | 2.94691E-04 | 9.79729E-04 | -8.2644E-06 | -3.64238E-05 | 2.64487E-05 | -8.11723E-06 |
| 10 | -1.90909 | -1.11112E-03 | 5.28479E-04 | -1.2624E-04 | -9.92121E-06 | 2.82318E-06 | 8.43271E-07 | -3.14709E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5577 | mm | 0.0102 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.5931 | mm | 0.0719 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 1.82712). The patent means something else, or the number was misread.
