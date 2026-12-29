# Camera lens, 5 elements, 24.3 mm, f/3.62

- lens: US5398136A/embodiment-1
- source: US5398136A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.3
- f_number: 3.62
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Photographic lens system". It has 5 elements and
2 aspheric surfaces. The focal length is 24.3 mm at f/3.62.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.76 | 0.8 | 1.67339 / 29.25 | element 1 |
| 2 | 24.698 | 0.1 | air |  |
| 3 | 7.753 | 3.1 | 1.801 / 46.54 | element 2 |
| 4 | -103.911 | 0.5 | air |  |
| 5 | 85.119 | 1 | 1.64769 / 31.23 | element 3 |
| 6 | 23.151 | 1 | air | asphere |
| 7 | infinity | 2.6 | air | stop |
| 8 | -124.403 | 2.5 | 1.801 / 46.54 | element 4 |
| 9 | -17.443 | 4.6 | air | asphere |
| 10 | -7.407 | 1.8 | 1.57616 / 41.42 | element 5 |
| 11 | -23.877 | 8.974964 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 10.053 | 6.2583E-04 | 2.5669E-05 | -2.7096E-07 | 1.6181E-08 | -2.8044E-13 |
| 9 | 1.1464 | 1.9285E-05 | -5.8527E-06 | 1.3369E-07 | -2.0682E-09 | -6.0702E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.0972 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
