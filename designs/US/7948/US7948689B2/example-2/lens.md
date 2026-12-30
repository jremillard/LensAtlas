# Miniature camera lens, 2 elements, 2.794 mm, f/2.8

- lens: US7948689B2/example-2
- source: US7948689B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.794
- f_number: 2.8
- half_field_deg: 31.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.794 mm at f/2.8, with a half field of 31.26 degrees.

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
- Half field: 31.257 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.15 | air |  |
| 3 | 0.864 | 0.694 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.548 | 0.441 | air | asphere |
| 5 | -5.799 | 1.34 | 1.58313 / 59.44 | element 2, asphere |
| 6 | -120.01 | 0.183 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.2553 | 1.2306E+00 | -3.3246E+00 | 1.0893E+01 | -1.565E+01 | 1.9178E+00 | 0 | 0 |
| 4 | -12.439 | 7.8085E-01 | 1.2038E-01 | -7.8099E+00 | 4.2961E+01 | 3.2977E+01 | -1.2882E+02 | -3.7294E+02 |
| 5 | 46.342 | -1.9729E-01 | -6.7193E-01 | 7.3529E-01 | 7.6995E+00 | -3.2527E+01 | 3.2427E+01 | -4.2488E+00 |
| 6 | 49.913 | 1.7132E-02 | -1.1411E-01 | 6.1206E-02 | -1.8247E-02 | 1.3883E-03 | -4.7975E-05 | -2.5439E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 5.3257E+00 | 3.0239E+01 |
| 6 | 2.1163E-06 | 4.5819E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.794 | mm | 0.0112 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 31.257 deg | 1.75 | mm | 0.035 | printed | lens table of Example 2 in text.md |
| bf | paraxial image distance from the last surface |  | 0.114 | mm | 0.006 | printed | last thickness of table 2 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.442 | mm | 0.00977 | printed | table 2 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -10.495 | mm | 0.042 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
