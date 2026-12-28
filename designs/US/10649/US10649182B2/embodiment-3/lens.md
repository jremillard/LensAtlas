# Miniature camera lens, 6 elements, 3.305 mm, f/2.2

- lens: US10649182B2/embodiment-3
- source: US10649182B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.305
- f_number: 2.2
- half_field_deg: 41.71
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.305 mm at f/2.2, with a half field of
41.71 degrees.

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
- Half field: 41.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop in the patent, stop |
| 2 | 3.429 | 0.202 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.32 | 0.043 | air | 2 in the patent, asphere |
| 4 | 1.707 | 0.238 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.52 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.658 | 0.612 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -100.922 | 0.546 | air | 6 in the patent, asphere |
| 8 | -4.167 | 0.31 | 1.883 / 40.77 | 7 in the patent, element 4, asphere |
| 9 | -2.379 | 0.344 | air | 8 in the patent, asphere |
| 10 | -0.747 | 0.25 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.147 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.446 | 0.97 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.37 | 0.826 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -73.965 | -1.6606E-01 | 2.7369E-01 | -2.1798E-01 | -4.5441E-02 | 1.2997E-01 | 3.5188E-01 | -4.5147E-01 |
| 3 | -8.826 | -3.2533E-01 | 1.8909E-01 | 1.7168E-01 | -2.0852E-01 | 3.4937E-02 | 8.9491E-03 | -1.4346E-01 |
| 4 | 1.9502 | -2.8499E-01 | 1.7582E-02 | 1.5622E-02 | -2.2926E-02 | -1.7924E-01 | 6.0122E-02 | -1.8539E-01 |
| 5 | -93.983 | 1.8391E-01 | 6.3676E-03 | -3.389E-01 | 1.4205E-01 | 2.1523E-01 | -2.0492E-01 | 4.7298E-02 |
| 6 | 1.2129 | -1.2839E-01 | 1.4028E-01 | -2.546E-01 | 1.721E-02 | 2.262E-01 | -2.0456E-01 | 4.7379E-02 |
| 7 | -109.91 | -7.309E-02 | -4.1303E-02 | -8.7215E-03 | -4.8266E-02 | 6.1523E-02 | -4.0644E-02 | 1.6625E-02 |
| 8 | -3.993 | -1.2164E-01 | -3.0237E-02 | 1.7105E-03 | -8.0767E-04 | 4.5256E-02 | 4.7315E-02 | -4.7228E-02 |
| 9 | 3.1096 | -8.4786E-02 | 2.4404E-02 | -5.534E-03 | 2.9525E-03 | 4.7779E-02 | 3.1253E-02 | -3.1393E-02 |
| 10 | -4.3546 | -1.5613E-01 | 1.3677E-02 | -3.2304E-02 | 2.4729E-02 | 3.5929E-02 | -2.6877E-03 | -1.9855E-02 |
| 11 | -4.8915 | -4.6632E-02 | -1.0908E-02 | 1.2437E-02 | 4.0792E-03 | 1.4876E-03 | 8.1243E-04 | -5.947E-04 |
| 12 | -12.298 | -1.1843E-01 | 2.046E-02 | 1.6788E-03 | 1.8219E-07 | -8.595E-05 | -2.4028E-05 | 5.018E-06 |
| 13 | -4.9721 | -5.8753E-02 | 1.5137E-02 | -2.8381E-03 | 2.4539E-04 | 5.6458E-07 | -1.6959E-06 | 7.6092E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.305 | mm | 0.0132 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.71 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
