# Miniature camera lens, 7 elements, 7.35 mm, f/2.3

- lens: US9146380B2/example-4
- source: US9146380B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.35
- f_number: 2.3
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.35 mm at f/2.3, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.284 | 1.097 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -41.278 | -0.061 | air | asphere |
| 3 | infinity | 0.104 | air | stop |
| 4 | 16.339 | 0.299 | 1.6355 / 24 | element 2, asphere |
| 5 | 6.448 | 0.078 | air | asphere |
| 6 | 15.586 | 0.602 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -30.644 | 0.812 | air | asphere |
| 8 | -3.447 | 0.534 | 1.6355 / 24 | element 4, asphere |
| 9 | -3.472 | 0.034 | air | asphere |
| 10 | -44.466 | 0.887 | 1.6355 / 24 | element 5, asphere |
| 11 | 14.579 | 0.392 | air | asphere |
| 12 | 7.094 | 1.189 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 5.783 | 0.373 | air | asphere |
| 14 | 9.726 | 1.627 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.323 | 0.44 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.169E-03 | -4.078E-04 | -3.491E-04 | -2.123E-05 | 2.61E-07 | 6.742E-07 | 1.211E-07 |
| 2 | 0 | 1.162E-02 | -1.409E-02 | 5.302E-03 | -9.313E-04 | 7.885E-05 | -7.132E-06 | 2.874E-07 |
| 4 | 0 | 1.251E-02 | -1.964E-02 | 7.896E-03 | -1.291E-03 | 8.829E-05 | -2.178E-06 | -3.084E-06 |
| 5 | 0 | 7.229E-03 | -1.23E-02 | 3.715E-03 | -2.866E-04 | -3.531E-05 | -1.328E-05 | -6.873E-07 |
| 6 | 0 | 1.555E-02 | -2.281E-03 | 1.218E-03 | -3.654E-05 | -1.982E-05 | -2.664E-06 | -1.933E-06 |
| 7 | 0 | -1.141E-03 | 1.452E-03 | 7.45E-04 | -5.151E-04 | 7.445E-05 | 9.947E-06 | -5.225E-06 |
| 8 | 0 | -1.467E-02 | 1.999E-03 | 4.477E-05 | -2.515E-04 | 5.378E-06 | 3.933E-06 | 8.021E-07 |
| 9 | 0 | -7.606E-03 | 2.109E-03 | 2.004E-04 | 2.437E-05 | -2.679E-05 | 3.037E-07 | 3.357E-06 |
| 10 | 0 | -9.676E-03 | -1.147E-03 | -9.354E-05 | -6.363E-06 | -1.932E-06 | 5.625E-07 | -3.675E-07 |
| 11 | 0 | -9.125E-03 | -7.163E-04 | 1.216E-04 | 2.175E-06 | 1.429E-07 | -5.588E-08 | -2.586E-09 |
| 12 | 0 | -1.277E-02 | -2.629E-04 | -4.583E-07 | 2.11E-06 | 4.167E-07 | 2.44E-08 | -4.222E-09 |
| 13 | 0 | -1.036E-02 | -1.347E-04 | 2.262E-05 | -7.439E-07 | -2.085E-08 | 7.659E-10 | 6.534E-11 |
| 14 | 0 | -1.971E-02 | 1.286E-03 | -2.255E-05 | -2.662E-07 | -1.014E-10 | 4.672E-11 | 1.067E-11 |
| 15 | -5.53 | -8.68E-03 | 4.453E-04 | -1.374E-05 | 1.561E-07 | 1.084E-08 | -5.127E-10 | 6.326E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.35 | mm | 0.0294 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
