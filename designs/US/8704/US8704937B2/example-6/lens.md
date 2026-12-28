# Wide-angle lens, 4 elements, 2.393 mm, f/2.4

- lens: US8704937B2/example-6
- source: US8704937B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.393
- f_number: 2.4
- half_field_deg: 46.25
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system, imaging
device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 2.393
mm at f/2.4, with a half field of 46.25 degrees.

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
- Half field: 46.246 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.039 | air | stop |
| 2 | 2.295 | 0.531 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -7.121 | 0.305 | air | asphere |
| 4 | -27.157 | 0.309 | 1.63469 / 23.87 | element 2, asphere |
| 5 | 2.048 | 0.14 | air | asphere |
| 6 | 9.756 | 0.933 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -0.538 | 0.05 | air | asphere |
| 8 | -1000 | 0.42 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.625 | 1.069 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.6468 | -9.8136E-02 | 3.9837E-01 | -1.5006E+00 | 1.307E+00 | 0 | 0 |
| 3 | 76.989 | -2.8269E-01 | 7.3396E-02 | -2.2797E-01 | 3.0546E-01 | 0 | 0 |
| 4 | 90 | -7.9868E-01 | 7.9493E-02 | 1.1196E-01 | 1.5519E+00 | -1.4076E+00 | 0 |
| 5 | -22.328 | -3.5435E-01 | 6.6078E-02 | 2.1063E-01 | -1.5198E-01 | 5.0563E-03 | 0 |
| 6 | -90 | -2.281E-01 | 3.7168E-01 | -4.2824E-01 | 3.4004E-01 | -1.2098E-01 | 0 |
| 7 | -2.9545 | -3.1932E-01 | 3.6738E-01 | -3.2191E-01 | 2.4132E-01 | -6.32E-02 | 0 |
| 8 | -90 | 2.0753E-02 | -9.0715E-02 | 6.7408E-02 | -2.8842E-02 | 7.41E-03 | -8.0302E-04 |
| 9 | -5.1814 | -9.4583E-02 | 4.8847E-02 | -3.0242E-02 | 1.1189E-02 | -2.1166E-03 | 1.5791E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.393 | mm | 0.00957 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.246 deg | 2.39 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
