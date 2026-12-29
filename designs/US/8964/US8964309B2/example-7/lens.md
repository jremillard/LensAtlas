# Miniature camera lens, 5 elements, 3.85 mm

- lens: US8964309B2/example-7
- source: US8964309B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.2
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.85 mm, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.22 | air | stop |
| 2 | 1.823 | 0.46 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -18.91 | 0.14 | air | asphere |
| 4 | infinity | 0.3 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.391 | 0.27 | air | asphere |
| 6 | 2.565 | 0.46 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 10.769 | 0.7 | air | asphere |
| 8 | -7.435 | 0.45 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.107 | 0.37 | air | asphere |
| 10 | -2.187 | 0.31 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 1.65 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.026 | 2.12528E-03 | -1.70976E-03 | 3.36107E-03 | -1.13367E-03 | 0 | 0 |
| 3 | 0 | 1.25153E-02 | 1.35944E-01 | -1.94045E-01 | 8.74649E-02 | 0 | 0 |
| 4 | 0 | -5.53431E-02 | 3.15721E-01 | -4.32922E-01 | 1.98269E-01 | 0 | 0 |
| 5 | -18.6 | 1.16418E-02 | 1.66793E-01 | -2.05987E-01 | 7.69319E-02 | 1.61737E-03 | 0 |
| 6 | -32.522 | 3.5156E-02 | -1.28433E-01 | 1.24902E-01 | -3.4311E-02 | -1.10491E-03 | 0 |
| 7 | 1.661 | -9.03413E-02 | 2.92763E-02 | -5.91969E-02 | 4.20709E-02 | -2.16715E-03 | 0 |
| 8 | 0 | -4.79186E-02 | -7.43705E-04 | 1.57914E-02 | -2.85907E-02 | 8.09489E-03 | 0 |
| 9 | -4.519 | -9.75737E-02 | 7.48277E-02 | -2.14032E-02 | 4.11549E-03 | -5.32144E-04 | 0 |
| 10 | -6.471 | -7.49255E-02 | 2.33301E-02 | 3.42532E-04 | -7.80588E-04 | 8.97567E-05 | -2.84149E-06 |
| 11 | -13.814 | -7.02329E-02 | 2.64395E-02 | -8.74225E-03 | 1.7365E-03 | -2.0611E-04 | 1.13477E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
