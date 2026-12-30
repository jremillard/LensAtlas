# Miniature camera lens, 2 elements, 2.79 mm, f/2.8

- lens: US7948689B2/example-4
- source: US7948689B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.79
- f_number: 2.8
- half_field_deg: 31.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.79 mm at f/2.8, with a half field of 31.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.184 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.14 | air |  |
| 3 | 0.894 | 0.634 | 1.61154 / 61.22 | element 1, asphere |
| 4 | 1.504 | 0.524 | air | asphere |
| 5 | -10.958 | 1.354 | 1.61154 / 61.22 | element 2, asphere |
| 6 | -120.384 | 0.202 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -10.7358 | 1.73273E+00 | -5.80219E+00 | 1.70399E+01 | -2.45096E+01 | 1.06381E+01 | 0 | 0 |
| 4 | -1.53715 | 4.14571E-01 | -2.07395E-01 | 4.5799E+00 | -7.3862E+00 | 1.7247E+00 | 1.4736E+02 | -3.06202E+02 |
| 5 | -30 | -2.14136E-01 | -3.87589E-01 | 1.64859E+00 | -3.95328E+00 | 2.66324E+00 | 0 | 0 |
| 6 | -30 | -2.69672E-02 | -1.45954E-02 | -1.72602E-02 | 1.15055E-02 | -2.74164E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 31.184 deg | 1.75 | mm | 0.035 | printed | lens table of Example 4 in text.md |
| bf | paraxial image distance from the last surface |  | 0.111 | mm | 0.006 | printed | last thickness of table 4 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.584 | mm | 0.0103 | printed | table 4 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -19.806 | mm | 0.0792 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
