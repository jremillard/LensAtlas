# Camera lens, 6 elements, 4.53 mm, f/2.4

- lens: US5999338A/embodiment-3
- source: US5999338A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 2.4
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 6 elements and
2 aspheric surfaces. The focal length is 4.53 mm at f/2.4, with a half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.6966 / 53.1 | element 1, asphere |
| 2 | -26.26 | 1.7 | air | asphere |
| 3 | -24.898 | 0.7 | 1.80831 / 46.3 | element 2 |
| 4 | 4.5 | 0.9 | air |  |
| 5 | 14.613 | 2.5 | 1.85504 / 23.6 | element 3 |
| 6 | -12.99 | 4 | air |  |
| 7 | -13.871 | 0.7 | 1.85504 / 23.6 | element 4 |
| 8 | 4.664 | 3.4 | 1.7469 / 49 | element 5 |
| 9 | -6.015 | 0.2 | air |  |
| 10 | 9.852 | 2.5 | 1.83929 / 37.1 | element 6 |
| 11 | -102.548 | 2 | air |  |
| 12 | infinity | 2.3 | 1.51825 / 63.8 |  |
| 13 | infinity | 2.831971 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.013255E-04 | -9.18393E-06 | 4.177927E-09 | 2.850887E-10 |
| 2 | 0 | 8.922627E-04 | -3.329932E-05 | 6.182676E-07 | -4.46651E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the third and the fourth lens.
- Index: the patent says that the index is at the d line, but all 6 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.51825 is the glass or plastic with 1.51633 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
