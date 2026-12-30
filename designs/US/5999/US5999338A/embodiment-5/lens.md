# Camera lens, 6 elements, 4.52 mm, f/2.4

- lens: US5999338A/embodiment-5
- source: US5999338A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.4
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 6 elements and
2 aspheric surfaces. The focal length is 4.52 mm at f/2.4, with a half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.5 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 412.575 | 3.1 | 1.49217 / 57.3 | element 1, asphere |
| 2 | -24.916 | 0.2 | air | asphere |
| 3 | -25.106 | 0.7 | 1.71615 / 53.7 | element 2 |
| 4 | 4.5 | 1.1 | air |  |
| 5 | 14.011 | 2.5 | 1.85504 / 23.6 | element 3 |
| 6 | -14.811 | 5 | air |  |
| 7 | -15.111 | 0.7 | 1.85504 / 23.6 | element 4 |
| 8 | 4.731 | 3.6 | 1.71615 / 53.7 | element 5 |
| 9 | -6.126 | 0.2 | air |  |
| 10 | 9.873 | 2.5 | 1.83962 / 42.8 | element 6 |
| 11 | -89.575 | 2 | air |  |
| 12 | infinity | 2.3 | 1.51825 / 63.8 |  |
| 13 | infinity | 2.954732 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.340849E-04 | -5.165226E-06 | 4.138435E-08 | 3.616587E-10 |
| 2 | 0 | 1.139223E-03 | -4.197948E-05 | 4.103195E-07 | -8.943252E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.47 | mm | 0.0259 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the third and the fourth lens.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51825 is the glass or plastic with 1.51633 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
