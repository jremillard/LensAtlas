# Camera lens, 5 elements, 24.3 mm, f/3.62

- lens: US5398136A/embodiment-2
- source: US5398136A
- example: Embodiment 2, in text.md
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
| 1 | -32.334 | 1 | 1.75 / 25.14 | element 1 |
| 2 | 33.696 | 1.5 | air |  |
| 3 | 7.872 | 3.2 | 1.8042 / 46.5 | element 2 |
| 4 | 99.501 | 0.8 | air |  |
| 5 | 38.123 | 1.2 | 1.7552 / 27.51 | element 3 |
| 6 | 15.792 | 1 | air | asphere |
| 7 | infinity | 2.5 | air | stop |
| 8 | 95.042 | 2.7 | 1.5834 / 30.23 | element 4 |
| 9 | -12.5 | 4.2 | air | asphere |
| 10 | -7.246 | 1.8 | 1.75 / 25.14 | element 5 |
| 11 | -23.669 | 8.774315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.10246 | 7.0434E-04 | 2.0842E-05 | -3.6425E-10 | 1.6022E-08 | -7.4142E-13 |
| 9 | 1.4876 | -8.4444E-06 | -5.0966E-06 | 8.1658E-08 | -2.7333E-09 | 5.944E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.3 | mm | 0.0972 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
