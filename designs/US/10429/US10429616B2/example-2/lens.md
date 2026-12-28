# Miniature camera lens, 5 elements, 3.98 mm, f/2.23

- lens: US10429616B2/example-2
- source: US10429616B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 2.23
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.98 mm at f/2.23, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.56056 | 0.583 | 1.544 / 55.57 | element 1, asphere |
| 3 | 26.80109 | 0.023 | air | asphere |
| 4 | 8.73695 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.70027 | 0.363 | air | asphere |
| 6 | 34.57651 | 0.441 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.442 | air | asphere |
| 8 | -8.77001 | 0.579 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.1486 | 0.281 | air | asphere |
| 10 | -2.53481 | 0.555 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.75621 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.43179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.240529E-03 | -6.336851E-02 | 1.308109E-01 | -1.169101E-01 | 0 | 0 | 0 |
| 3 | 0 | -1.563956E-01 | 6.364296E-01 | -1.073601E+00 | 5.223934E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.597128E-01 | 7.156695E-01 | -1.076893E+00 | 4.062211E-01 | 1.252621E-01 | 0 | 0 |
| 5 | -5.068472 | 2.636697E-03 | 2.015644E-01 | -1.236456E-01 | -1.053361E-01 | 1.56551E-01 | 0 | 0 |
| 6 | 0 | -1.339025E-01 | -1.440998E-02 | 7.493373E-02 | -6.358959E-02 | 6.984236E-02 | 0 | 0 |
| 7 | 0 | -1.028082E-01 | -7.327623E-02 | 9.48524E-02 | -8.553052E-02 | 5.216489E-02 | 0 | 0 |
| 8 | 0 | 7.60014E-03 | 1.57624E-03 | -5.58043E-02 | 2.997161E-02 | -9.57449E-03 | 2.239293E-03 | -6.577247E-05 |
| 9 | -5.771409 | -1.42715E-01 | 2.667844E-01 | -2.307502E-01 | 1.172813E-01 | -3.535014E-02 | 5.849207E-03 | -4.157181E-04 |
| 10 | 0 | -2.693519E-02 | 1.811724E-02 | 8.583729E-04 | -9.856002E-04 | 1.270532E-04 | -3.483129E-06 | -5.429639E-08 |
| 11 | -13.59327 | -6.61227E-02 | 2.484268E-02 | -7.31251E-03 | 1.239458E-03 | -1.144278E-04 | 3.41644E-06 | 1.513706E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
