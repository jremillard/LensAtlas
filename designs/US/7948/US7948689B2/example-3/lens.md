# Miniature camera lens, 2 elements, 2.822 mm, f/2.84

- lens: US7948689B2/example-3
- source: US7948689B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.822
- f_number: 2.84
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.822 mm at f/2.84, with a half field of 31.25 degrees.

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
- Half field: 31.251 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.147 | air |  |
| 3 | 0.871 | 0.694 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.564 | 0.431 | air | asphere |
| 5 | -5.838 | 1.39 | 1.58313 / 59.44 | element 2, asphere |
| 6 | -120.01 | 0.166 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.1638 | 1.2223E+00 | -3.287E+00 | 1.0559E+01 | -1.5427E+01 | 4.4932E+00 | 0 | 0 |
| 4 | -12.513 | 7.7223E-01 | 1.3583E-01 | -7.7431E+00 | 4.1292E+01 | 3.4657E+01 | -1.2013E+02 | -3.5656E+02 |
| 5 | 43.017 | -1.8757E-01 | -7.2692E-01 | 1.0085E+00 | 7.4166E+00 | -3.2128E+01 | 3.0776E+01 | -3.2938E+00 |
| 6 | -50 | 1.8971E-02 | -9.9647E-02 | 4.2011E-02 | -5.962E-03 | -1.3274E-03 | -1.268E-05 | 1.3112E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 7.5968E+00 | 2.8359E+01 |
| 6 | 4.7606E-06 | 4.1352E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.822 | mm | 0.0113 | printed | lens table of Example 3 in text.md |
| ih | image height of the chief ray, magnitude | 31.251 deg | 1.75 | mm | 0.035 | printed | lens table of Example 3 in text.md |
| bf | paraxial image distance from the last surface |  | 0.136 | mm | 0.006 | printed | last thickness of table 3 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.461 | mm | 0.00984 | printed | table 3 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -10.571 | mm | 0.0423 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
