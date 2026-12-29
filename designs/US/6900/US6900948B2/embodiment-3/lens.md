# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US6900948B2/embodiment-3
- source: US6900948B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.3133 | 0.3164 | 1.84666 / 23.8 | element 1 |
| 2 | -3.3382 | 0.3113 | air |  |
| 3 | -0.5367 | 0.3718 | 1.4902 / 57.5 | element 2, asphere |
| 4 | -0.6195 | 0.3123 | air | asphere |
| 5 | infinity | 0.1898 | air | stop |
| 6 | -1.137 | 0.6327 | 1.72916 / 54.7 | element 3 |
| 7 | -0.659 | 0.0396 | air |  |
| 8 | 0.5626 | 0.2215 | 1.4902 / 57.5 | element 4, asphere |
| 9 | 0.505 | 0.68 | air | asphere |
| 10 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.006156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.218 | 4.1917E-01 | 3.2949E+00 | -5.2974E+01 | 2.0428E+02 |
| 4 | -2.0069 | 1.3561E+00 | -4.9426E+00 | -3.0184E+01 | 4.5901E+02 |
| 8 | -0.5026 | -3.3312E-02 | -1.1781E+01 | 3.8501E+01 | -1.0537E+02 |
| 9 | -1.7306 | 1.7265E+00 | -1.7674E+01 | 4.015E+01 | -5.2184E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
