# Miniature camera lens, 3 elements, 1.99 mm, f/1.33

- lens: US11885930B2/example-6
- source: US11885930B2
- example: Example 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 1.33
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 3 elements and 6 aspheric surfaces. The focal length is 1.99 mm at
f/1.33, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.33 (focal length divided by entrance pupil diameter).
- Half field: 39 degrees.
- Image: surface 10, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.006 | air | stop |
| 2 | 2.920 | 0.641 | 1.535 / 56.0 | element 1, asphere |
| 3 | -4.773 | 0.447 | air | asphere |
| 4 | -0.404 | 0.246 | 1.535 / 56.0 | element 2, asphere |
| 5 | -0.849 | 0.031 | air | asphere |
| 6 | 0.737 | 1.279 | 1.535 / 56.0 | element 3, asphere |
| 7 | -13.899 | 0.438 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 9 | infinity | 0.460864 | air |  |
| 10 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.2716 | 9.6435E-02 | -1.7845E+00 | 9.1006E+00 | -2.798E+01 | 4.9739E+01 | -4.8503E+01 | 1.9754E+01 |
| 3 | 21.445 | -8.5606E-02 | -1.1697E+00 | 5.6335E+00 | -1.4317E+01 | 1.8812E+01 | -1.2536E+01 | 3.4738E+00 |
| 4 | -2.7651 | -4.0297E-01 | -2.7E+00 | 1.3469E+01 | -2.6854E+01 | 2.7396E+01 | -1.3331E+01 | 2.2864E+00 |
| 5 | -0.873 | 1.1702E-01 | -1.1433E+00 | 4.3132E+00 | -6.7759E+00 | 5.696E+00 | -2.4892E+00 | 4.3684E-01 |
| 6 | -8.3705 | 1.1936E-01 | -4.9267E-02 | 4.8564E-03 | -2.4469E-03 | 5.7198E-03 | -2.5052E-03 | 0 |
| 7 | -144.26 | 8.0378E-02 | -1.1089E-01 | 1.5919E-01 | -1.0604E-01 | 2.9266E-02 | -2.9198E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.5 for the last distance. There the rays do not meet: they come together 0.4609
  behind the last surface, and that distance is used here. The printed one may belong to another
  focus setting or be a misprint.
- Rays in the inner 85 percent of the aperture meet within 2.5 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
