# Miniature camera lens, 4 elements, 2.75 mm, f/2.7

- lens: US8422146B1/embodiment-6
- source: US8422146B1
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.7
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.75 mm at f/2.7, with a half field of 36.1
degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41703 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 2 | 11.9727 | 0.04 | air | asphere |
| 3 | infinity | 0.264 | air | stop |
| 4 | 28.5714 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.4004 | 0.218 | air | asphere |
| 6 | -2.77224 | 0.911 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.61415 | 0.058 | air | asphere |
| 8 | -18.1818 | 0.5 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.7928 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -12.2323 | 5.10029E-01 | -1.06088E+00 | 1.84196E+00 | -2.7589E+00 | 1.80386E+00 | -1.52815E+00 |
| 2 | -9.98978 | -7.22133E-02 | -2.3486E-01 | -3.41822E-01 | 3.07991E+00 | -2.01508E+01 | 3.80088E+01 |
| 4 | -1 | -2.95914E-01 | 3.40865E-01 | -8.28632E+00 | 3.95223E+01 | -9.874E+01 | 9.98312E+01 |
| 5 | -30 | 9.10533E-02 | -6.0703E-01 | 2.09979E+00 | -7.26054E+00 | 1.36069E+01 | -9.86533E+00 |
| 6 | 9.65883 | 8.50358E-02 | 6.29569E-01 | -1.64858E+00 | 4.9724E+00 | -7.68069E+00 | 4.57393E+00 |
| 7 | -3.69223 | -4.89251E-01 | 1.00204E+00 | -1.46165E+00 | 1.32361E+00 | -2.9369E-01 | -1.06183E-01 |
| 8 | -30 | -8.03293E-02 | 5.77086E-03 | 4.89152E-02 | -2.58314E-02 | 4.83545E-03 | -3.32426E-04 |
| 9 | -7.50404 | -1.42644E-01 | 8.32178E-02 | -3.99356E-02 | 1.05548E-02 | -1.27251E-03 | 2.77095E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.38 | mm | 0.011 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
