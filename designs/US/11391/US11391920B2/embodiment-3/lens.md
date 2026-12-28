# Miniature camera lens, 6 elements, 3.441 mm, f/1.8

- lens: US11391920B2/embodiment-3
- source: US11391920B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.441
- f_number: 1.8
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.441 mm at f/1.8, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.084 | air | stop in the patent, stop |
| 2 | 2.244 | 0.263 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.39 | 0.139 | air | 2 in the patent, asphere |
| 4 | -23.037 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 7.36 | 0.06 | air | 4 in the patent, asphere |
| 6 | 1.38 | 0.654 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 9.794 | 0.229 | air | 6 in the patent, asphere |
| 8 | 7.098 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 3.326 | 0.551 | air | 8 in the patent, asphere |
| 10 | -7.424 | 0.53 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -2.178 | 0.308 | air | 10 in the patent, asphere |
| 12 | 1.306 | 0.586 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.898 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.446 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.1461 | -2.5141E-02 | -9.744E-02 | 5.4074E-02 | -2.975E-02 | 0 | 0 | 0 |
| 3 | -8.0639 | 4.9695E-02 | -3.9042E-01 | 2.5012E-01 | -5.5564E-02 | 0 | 0 | 0 |
| 4 | 90 | 1.3288E-01 | -5.7329E-01 | 7.5635E-01 | -4.5914E-01 | 1.0742E-01 | 0 | 0 |
| 5 | 12.472 | -1.5852E-01 | -1.2552E-01 | 5.0661E-01 | -4.5528E-01 | 1.3098E-01 | 0 | 0 |
| 6 | 0.045219 | -2.8938E-01 | 2.8715E-01 | -2.6432E-01 | 1.2326E-01 | -3.1358E-02 | 0 | 0 |
| 7 | -41.88 | 1.262E-02 | -2.8541E-02 | -7.8867E-02 | 9.5723E-02 | -2.6574E-02 | -3.8162E-03 | 0 |
| 8 | 26.463 | -2.5001E-01 | 1.439E-01 | -2.7693E-01 | 3.9388E-01 | -2.1343E-01 | 3.7006E-02 | 0 |
| 9 | 2.0098 | -1.9737E-01 | 1.1351E-01 | -1.159E-01 | 1.3927E-01 | -6.6978E-02 | 7.5627E-03 | 1.2575E-03 |
| 10 | 7.9495 | 3.6826E-02 | -3.0437E-02 | 1.2361E-02 | -2.213E-02 | 1.0206E-02 | -1.3784E-03 | 0 |
| 11 | -1.2404 | -1.8059E-01 | 4.1788E-01 | -5.5491E-01 | 4.6615E-01 | -2.4401E-01 | 7.0272E-02 | -8.2502E-03 |
| 12 | -8.4362 | -1.1183E-01 | 3.8107E-02 | -1.3325E-02 | 4.8443E-03 | -1.0631E-03 | 1.174E-04 | -5.1291E-06 |
| 13 | -3.4734 | -7.2246E-02 | 2.5895E-02 | -6.6867E-03 | 1.1525E-03 | -1.2903E-04 | 8.6283E-06 | -2.6202E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.441 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.8 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
