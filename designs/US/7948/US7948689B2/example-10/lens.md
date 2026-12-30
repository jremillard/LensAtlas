# Miniature camera lens, 2 elements, 2.962 mm, f/2.88

- lens: US7948689B2/example-10
- source: US7948689B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.962
- f_number: 2.88
- half_field_deg: 30.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.962 mm at f/2.88, with a half field of 30.57 degrees.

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
- Half field: 30.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.132 | air |  |
| 3 | 0.9122 | 0.712 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.623 | 0.534 | air | asphere |
| 5 | -6.492 | 1.063 | 1.58313 / 59.44 | element 2, asphere |
| 6 | infinity | 0.226 | air | asphere |
| 7 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.1 | air |  |
| 9 | infinity | 0.5 | 1.4714 / 65.19 |  |
| 10 | infinity | 0.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -8.133 | 1.3399E+00 | -4.2702E+00 | 1.4981E+01 | -2.4863E+01 | -4.2861E+01 | 2.8971E+02 | -4.1025E+02 |
| 4 | -0.76981 | 1.1273E-01 | 5.3316E+00 | -8.1061E+01 | 7.1866E+02 | -3.4288E+03 | 8.4841E+03 | -8.4484E+03 |
| 5 | 32.554 | -2.4743E-01 | 5.0391E-01 | -2.7155E+01 | 2.9494E+02 | -1.5857E+03 | 4.7267E+03 | -7.8968E+03 |
| 6 | 50 | -4.807E-02 | -1.1492E-01 | 1.278E-01 | -6.6923E-02 | -8.1202E-03 | 1.1984E-02 | 4.3399E-03 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 6.7724E+03 | -2.2455E+03 |
| 6 | -4.5224E-03 | 6.7811E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.962 | mm | 0.0118 | printed | lens table of Example 10 in text.md |
| bf | paraxial image distance from the last surface |  | 0.005 | mm | 0.0417 | printed | last thickness of table 10 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.609 | mm | 0.0104 | printed | table 10 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -11.133 | mm | 0.0445 | printed | table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed, the lens is sharp only near the axis: 0.006 mm at 12 degrees, 0.1 mm at 18 degrees.
  One or more high aspheric terms are misprinted; no single change of sign or power of ten puts it
  right.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
