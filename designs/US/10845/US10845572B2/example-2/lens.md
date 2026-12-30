# Camera lens, 6 elements, 18.49 mm, f/2.86

- lens: US10845572B2/example-2
- source: US10845572B2
- example: Example 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.49
- f_number: 2.86
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging optical system, imaging device, and
portable information terminal device". It has 6 elements and 3 aspheric surfaces. The focal length
is 18.49 mm at f/2.86, with a half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.912 | 0.8 | 1.58313 / 59.46 | element 1 |
| 2 | 13.136 | 2.36 | air | asphere |
| 3 | -21.409 | 0.6 | 1.6398 / 34.47 | element 2 |
| 4 | 8.362 | 2.87 | 1.883 / 40.76 | element 3 |
| 5 | -24.803 | 1.1 | air |  |
| 6 | infinity | 1.2 | air | stop |
| 7 | 13.834 | 2.69 | 1.883 / 40.76 | element 4 |
| 8 | -8.699 | 0.5 | 1.68893 / 31.07 | element 5 |
| 9 | 11.805 | 1.46 | air |  |
| 10 | -19.158 | 1 | 1.85135 / 40.1 | element 6, asphere |
| 11 | -19.589 | 12.755 | air | asphere |
| 12 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.69949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.68967E-04 | -4.58263E-07 | 4.00133E-07 | -1.35475E-08 | 3.17395E-10 | -1.3671E-12 |
| 10 | 0 | 8.14051E-05 | -5.35844E-06 | 0 | 0 | 0 | 0 |
| 11 | 8.84476 | 4.57704E-04 | 2.52368E-06 | 6.66033E-09 | 3.97299E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.49 | mm | 0.074 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
