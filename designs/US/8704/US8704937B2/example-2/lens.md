# Miniature camera lens, 4 elements, 2.536 mm, f/2.8

- lens: US8704937B2/example-2
- source: US8704937B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.536
- f_number: 2.8
- half_field_deg: 44.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.536 mm at f/2.8, with a half field of 44.19 degrees.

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
- Half field: 44.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.074 | air | stop |
| 2 | 3.243 | 0.447 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -3.008 | 0.349 | air | asphere |
| 4 | -8.166 | 0.26 | 1.63469 / 23.87 | element 2, asphere |
| 5 | 2.164 | 0.05 | air | asphere |
| 6 | 11.341 | 1.073 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -0.565 | 0.059 | air | asphere |
| 8 | -500 | 0.478 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.616 | 1.118 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -15.254 | -1.166E-01 | -2.3615E-02 | -5.4882E-01 | 4.8275E-02 | 0 | 0 |
| 3 | 16.811 | -1.8499E-01 | 1.3835E-01 | -3.5475E-01 | 7.7187E-01 | 0 | 0 |
| 4 | 39.892 | -6.2126E-01 | 3.7195E-01 | -1.9689E-02 | 2.9557E-01 | -4.1585E-01 | 0 |
| 5 | -33.683 | -2.7001E-01 | 1.961E-01 | 3.5236E-02 | -2.0855E-01 | 1.0067E-01 | 0 |
| 6 | 90 | -1.7605E-01 | 3.2712E-01 | -2.6924E-01 | 1.6605E-01 | -4.4667E-02 | 0 |
| 7 | -3.1627 | -3.1421E-01 | 3.1128E-01 | -2.4095E-01 | 1.4896E-01 | -4.7664E-03 | 0 |
| 8 | -90 | -1.0588E-01 | -7.9917E-02 | 1.2471E-01 | -5.6236E-02 | 5.375E-04 | 2.442E-03 |
| 9 | -5.4049 | -1.2955E-01 | 6.0654E-02 | -2.0328E-02 | 4.2656E-03 | -6.2034E-04 | 4.1973E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.536 | mm | 0.0101 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.19 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
