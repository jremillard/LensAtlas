# Camera lens, 5 elements, 28.775 mm, f/2.88

- lens: US9170399B2/example-3
- source: US9170399B2
- example: Example 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.775
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 5
elements and one aspheric surface. The focal length is 28.775 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3942 | 0.81 | 1.72825 / 28.46 | element 1 |
| 2 | 7.0008 | 4 | 1.882997 / 40.76 | element 2 |
| 3 | 29.9374 | 2.49 | air |  |
| 4 | infinity | 4.08 | air | stop |
| 5 | -8.3879 | 3.5 | 1.80348 / 40.45 | element 3, asphere |
| 6 | -7.3035 | 1.7 | air |  |
| 7 | -8 | 0.85 | 1.784723 / 25.68 | element 4 |
| 8 | -22.1257 | 2.73 | air |  |
| 9 | 41.4637 | 4.6 | 1.834807 / 42.71 | element 5 |
| 10 | -60.5743 | 2.49 | air |  |
| 11 | infinity | 2.8 | 1.55 / 55 |  |
| 12 | infinity | 6.437393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.28842467E-05 | -2.2404235E-04 | -2.78103185E-05 | 2.07187001E-06 | -3.29891731E-06 | 1.58262768E-06 | -4.14992777E-07 |

| surface | A10 |
|---|---|
| 5 | 3.08397746E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.775 | mm | 0.115 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
