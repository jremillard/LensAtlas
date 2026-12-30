# Miniature camera lens, 6 elements, 3.704 mm, f/2.88

- lens: US8368786B2/example-1
- source: US8368786B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.704
- f_number: 2.88
- half_field_deg: 31.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens including at
least one lens block wherein a lens portion or lens portions are formed on a lens substrate, image
pickup device, digital apparatus and manufacturing method of image pickup lens". It has 6 elements
and 6 aspheric surfaces. The focal length is 3.704 mm at f/2.88, with a half field of 31.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1456 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.252 | 0.25 | 1.52 / 57 | element 1, asphere |
| 2 | infinity | 0.5 | 1.474 / 56.4 | stop |
| 3 | infinity | 0.05 | 1.52 / 57 | element 2 |
| 4 | 4.909 | 0.442 | air | asphere |
| 5 | -1.885 | 0.05 | 1.52 / 57 | element 3, asphere |
| 6 | infinity | 0.5 | 1.474 / 56.4 |  |
| 7 | infinity | 0.25 | 1.52 / 57 | element 4 |
| 8 | -2.175 | 0.424 | air | asphere |
| 9 | 3.265 | 0.156 | 1.52 / 57 | element 5, asphere |
| 10 | infinity | 0.5 | 1.474 / 56.4 |  |
| 11 | infinity | 0.088 | 1.55 / 32 | element 6 |
| 12 | 1.551 | 0.531 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.054 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.305958 | -1.30816E-02 | -3.81369E-03 | -7.05497E-03 | -1.52999E-02 | 0 |
| 4 | 20.2241 | 2.10611E-02 | -1.71489E-01 | 5.18291E-01 | -8.3128E-01 | 0 |
| 5 | 5.15349 | -1.46432E-03 | 7.41202E-02 | 3.20063E-01 | -3.56834E-01 | 4.11694E-02 |
| 8 | 2.05378 | -4.35175E-02 | 8.80698E-02 | 5.60302E-02 | 1.74354E-03 | -1.20205E-02 |
| 9 | 0.0324213 | -2.92113E-01 | 1.2251E-01 | -3.35706E-03 | -7.41606E-03 | 1.19605E-03 |
| 12 | -6.34748 | -9.61452E-02 | 2.679E-02 | -6.67033E-03 | 8.92508E-04 | -1.39287E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.704 | mm | 0.0148 | printed | lens table of Example 1 in text.md |
| bf | paraxial image distance from the last surface |  | 0.054 | mm | 0.006 | printed | last thickness of table 1 in text.md |
| f_b1 | focal length of surfaces 1 to 4 |  | 3.00 | mm | 0.012 | printed | table 1 in text.md |
| f_b2 | focal length of surfaces 5 to 8 |  | -690.94 | mm | 35.5 | printed | table 1 in text.md |
| f_b3 | focal length of surfaces 9 to 12 |  | -5.98 | mm | 0.0239 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
