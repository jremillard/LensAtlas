# Camera lens, 4 elements, 5.52 mm, f/2.85

- lens: US6476982B1/embodiment-7
- source: US6476982B1
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.85
- half_field_deg: 30.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Casio Computer Co., Ltd. from the patent "Photographing lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 5.52 mm at f/2.85, with a half field of 30.57
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.565 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.003 | 1.26 | 1.7725 / 49.62 | element 1 |
| 2 | -6.899 | 0.5 | 1.69895 / 30.05 | element 2 |
| 3 | 4.953 | 0.98 | air |  |
| 4 | -3.378 | 0.81 | 1.49241 / 57.93 | element 3, asphere |
| 5 | -2.5 | 0.14 | air | asphere |
| 6 | 4.273 | 1 | 1.49241 / 57.93 | element 4, asphere |
| 7 | 2.82 | 0.61 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.996812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -37.6833 | -4.58409E-02 | 7.4123E-03 | 0 | 0 |
| 5 | -16.8226 | -5.27385E-02 | 7.10354E-03 | 2.13133E-03 | 7.4654E-05 |
| 6 | 3.16915 | -6.83856E-02 | 5.12184E-03 | -1.10503E-04 | -1.56553E-04 |
| 7 | -20.01 | -7.58354E-03 | -4.61183E-03 | 9.55984E-04 | -8.76261E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.94 | mm | 0.00776 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two planes in front of surface 1, the two faces of the aperture stop: one 0.2 in
  front of it, the other one at the front of surface 1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
