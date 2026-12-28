# Miniature camera lens, 5 elements, 4.172 mm, f/2.81

- lens: US8654242B2/example-3
- source: US8654242B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.172
- f_number: 2.81
- half_field_deg: 34.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.172 mm at f/2.81, with a half field of 34.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.748 | 0.745 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -19.56 | 0.021 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 8.299 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 2.338 | 0.526 | air | asphere |
| 6 | -6.98 | 0.842 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.881 | 0.316 | air | asphere |
| 8 | -1.649 | 0.556 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.137 | 0.445 | air | asphere |
| 10 | -1.497 | 0.4 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 5.41 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.15766 | -1.4963E-03 | 4.8359E-03 | -1.3113E-02 | -4.3792E-03 | 3.1241E-02 | -2.5907E-02 |
| 2 | -25.456 | 4.3701E-02 | -6.4451E-02 | 2.3148E-02 | 2.3833E-02 | -1.5489E-01 | 9.9605E-02 |
| 4 | 12.894 | 3.131E-03 | 8.6051E-03 | -1.9821E-01 | 2.9891E-01 | -2.1295E-01 | -2.0786E-02 |
| 5 | -3.37 | 2.6003E-02 | 6.1884E-02 | -1.6311E-01 | 2.217E-01 | -1.1659E-01 | -6.3095E-03 |
| 6 | 0.82099 | -4.138E-02 | -4.5417E-02 | 2.5176E-02 | 3.5102E-02 | -8.0497E-02 | 4.4465E-02 |
| 7 | 0.19392 | -2.8552E-03 | -2.4011E-02 | 1.1594E-02 | -5.7039E-03 | -6.2721E-03 | 4.4606E-03 |
| 8 | 0.3424 | -4.3883E-02 | 6.1029E-02 | -5.7459E-03 | -3.7261E-03 | -1.0637E-03 | 2.3848E-03 |
| 9 | -1.6292 | -6.8873E-02 | 4.2844E-02 | -4.1365E-03 | 2.0662E-03 | -4.1222E-04 | -6.7005E-05 |
| 10 | -1.6831 | -5.0598E-02 | 2.9098E-02 | -1.5805E-03 | -1.0577E-03 | 2.2674E-04 | -1.4088E-05 |
| 11 | 3.7594 | -7.7861E-02 | 1.6464E-02 | -3.0191E-03 | 4.2424E-04 | -4.8571E-05 | 2.2523E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.172 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.796 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
