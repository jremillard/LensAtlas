# Miniature camera lens, 5 elements, 3.9 mm

- lens: US8964309B2/example-9
- source: US8964309B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.2
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.9 mm, with a half field of 36.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 2.265 | 0.46 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -7.815 | 0.15 | air | asphere |
| 4 | infinity | 0.3 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.313 | 0.32 | air | asphere |
| 6 | 2.565 | 0.45 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 10.768 | 0.68 | air | asphere |
| 8 | -9.33 | 0.55 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.075 | 0.39 | air | asphere |
| 10 | -2.147 | 0.3 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 1.896 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.067 | 6.22689E-03 | 1.00217E-02 | -1.03713E-04 | 7.13189E-04 | 0 | 0 |
| 3 | 0 | 2.57374E-02 | 1.59908E-01 | -2.11896E-01 | 6.13119E-02 | 0 | 0 |
| 4 | 0 | -9.19699E-02 | 3.27238E-01 | -4.04625E-01 | 1.02229E-01 | 0 | 0 |
| 5 | -19.272 | -1.64795E-02 | 1.46338E-01 | -2.05354E-01 | 7.45224E-02 | -1.13963E-02 | 0 |
| 6 | -29.871 | 3.50064E-02 | -1.26351E-01 | 1.21703E-01 | -3.60419E-02 | 1.5336E-03 | 0 |
| 7 | -15.448 | -9.1017E-02 | 2.80349E-02 | -6.18284E-02 | 4.1287E-02 | -1.52245E-03 | 0 |
| 8 | 0 | -4.24855E-02 | 1.13239E-03 | 1.8784E-02 | -2.76789E-02 | 7.7798E-03 | 0 |
| 9 | -3.858 | -9.69825E-02 | 7.5796E-02 | -2.10361E-02 | 4.21519E-03 | -5.15564E-04 | 0 |
| 10 | -7.054 | -7.41543E-02 | 2.34448E-02 | 3.61515E-04 | -7.77666E-04 | 9.00354E-05 | -2.85599E-06 |
| 11 | -15.885 | -7.03423E-02 | 2.70188E-02 | -8.65997E-03 | 1.74296E-03 | -2.06315E-04 | 1.11274E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
