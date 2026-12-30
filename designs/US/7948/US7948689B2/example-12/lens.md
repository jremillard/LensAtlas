# Miniature camera lens, 2 elements, 2.856 mm, f/2.85

- lens: US7948689B2/example-12
- source: US7948689B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.856
- f_number: 2.85
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.856 mm at f/2.85, with a half field of 30.2 degrees.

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
- Half field: 30.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.1232 | air |  |
| 3 | 0.9181 | 0.7015 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.6817 | 0.5159 | air | asphere |
| 5 | -8.4659 | 1.2482 | 1.58313 / 59.44 | element 2, asphere |
| 6 | infinity | 0.1645 | air | asphere |
| 7 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.75211 | -3.12854E-02 | 7.0636E-01 | -2.26249E+00 | 1.1225E+01 | -2.54535E+01 | 1.95012E+01 | 0 |
| 4 | -20.8537 | -9.40036E-03 | 7.83522E-01 | -1.67942E+00 | 9.44396E+00 | -2.261E+01 | 5.03032E+00 | 2.02874E+02 |
| 5 | -50 | -2.01914E-02 | -1.36749E-01 | -1.28693E+00 | 2.01103E+00 | 8.36091E+00 | -3.97735E+01 | 3.24045E+01 |
| 6 | 0 | 0 | 2.8071E-02 | -2.03254E-01 | 1.55952E-01 | -4.73225E-02 | -8.90531E-03 | 1.81231E-03 |

| surface | A16 | A18 | A20 |
|---|---|---|---|
| 3 | 0 | 0 | 0 |
| 4 | -4.06727E+02 | 0 | 0 |
| 5 | 3.19637E+01 | 0 | 0 |
| 6 | 6.36243E-03 | -3.17275E-03 | 3.92206E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.856 | mm | 0.0114 | printed | lens table of Example 12 in text.md |
| bf | paraxial image distance from the last surface |  | 0.354 | mm | 0.0597 | printed | last thickness of table 12 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.591 | mm | 0.0104 | printed | table 12 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -14.518 | mm | 0.0581 | printed | table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
