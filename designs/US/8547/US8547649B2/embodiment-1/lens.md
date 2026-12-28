# Miniature camera lens, 5 elements, 3.69 mm, f/2.2

- lens: US8547649B2/embodiment-1
- source: US8547649B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Five-piece optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.69 mm at f/2.2, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.845499 | 0.997785 | 1.535 / 56 | element 1, asphere |
| 3 | -2.69737 | 0.031718 | air | asphere |
| 4 | 4.709608 | 0.314456 | 1.632 / 23 | element 2, asphere |
| 5 | 1.928305 | 0.615746 | air | asphere |
| 6 | -2.42354 | 0.740778 | 1.535 / 56 | element 3, asphere |
| 7 | -1.05964 | 0.034467 | air | asphere |
| 8 | -7.75401 | 0.406171 | 1.632 / 23 | element 4, asphere |
| 9 | -51.0272 | 0.041449 | air | asphere |
| 10 | 1.901796 | 0.439878 | 1.535 / 56 | element 5, asphere |
| 11 | 0.885483 | 0.40108 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.167336 |  |
| 13 | infinity | 0.73961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.55074 | -1.1793128E-02 | -8.997465E-03 | -3.5703717E-02 | 1E-02 |
| 3 | 0.954687 | -8.3408296E-02 | 9.5396616E-02 | -5.4189771E-02 | 2.863388E-03 |
| 4 | 11.89479 | -1.4644683E-01 | 1.03507E-01 | -4.745912E-03 | -1.3769836E-02 |
| 5 | -1.77103 | -3.5648E-02 | 1.351734E-03 | 4.2839424E-02 | -1.5519036E-02 |
| 6 | -8.48652 | -8.497149E-03 | 3.9390254E-02 | -2.3223567E-02 | 5.723045E-03 |
| 7 | -2.80434 | 1.71236E-03 | -2.1513569E-02 | 2.1212353E-02 | -3.56209E-03 |
| 8 | -983.984 | 3.65087E-02 | -3.9028705E-02 | 7.040743E-03 | -9.34125E-04 |
| 9 | 678.4531 | 2.85167E-02 | -3.1668274E-02 | 3.283609E-03 | 4.13163E-04 |
| 10 | -36.9833 | -6.893151E-02 | 1.0119E-04 | 3.24649E-03 | -3.08073E-04 |
| 11 | -5.76633 | -6.5707402E-02 | 1.4496323E-02 | -1.738823E-03 | 4.28E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
