# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11391920B2/embodiment-1
- source: US11391920B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.5 mm at f/1.8, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.49 | 0.29 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.533 | 0.099 | air | 2 in the patent, asphere |
| 4 | -173.249 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 8.953 | 0.06 | air | 4 in the patent, asphere |
| 6 | 1.537 | 0.382 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 2.438 | 0.294 | air | 6 in the patent, asphere |
| 8 | 3.047 | 0.251 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 1.96 | 0.145 | air | 8 in the patent, asphere |
| 10 | 9.986 | 0.622 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -2.369 | 0.994 | air | 10 in the patent, asphere |
| 12 | 1.15 | 0.473 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.848 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.406 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4244 | -2.7201E-02 | 7.2388E-03 | -1.6358E-02 | 5.8563E-05 | 0 | 0 | 0 |
| 3 | -40.481 | -7.3757E-03 | -2.4147E-01 | 2.9621E-01 | -1.1191E-01 | 0 | 0 | 0 |
| 4 | -90 | 5.2233E-02 | -3.7467E-01 | 6.062E-01 | -3.9848E-01 | 1.053E-01 | 0 | 0 |
| 5 | 36.442 | -4.2511E-02 | -2.2416E-01 | 5.0076E-01 | -4.5711E-01 | 1.6822E-01 | 0 | 0 |
| 6 | 0.49507 | -2.1304E-01 | 3.8839E-02 | -6.1935E-02 | -3.0026E-02 | 3.1353E-02 | 0 | 0 |
| 7 | 0.77957 | -7.6728E-02 | 1.3622E-02 | -1.2567E-01 | 5.5696E-02 | 0 | 0 | 0 |
| 8 | 3.9377 | -3.3504E-01 | 1.8616E-01 | -1.2952E-01 | 6.3838E-02 | -3.2722E-03 | -5.9456E-03 | 0 |
| 9 | -7.8911 | -1.8667E-01 | 1.4765E-01 | -1.0921E-01 | 3.5516E-03 | 9.2564E-02 | -6.5094E-02 | 1.2629E-02 |
| 10 | -90 | -5.132E-02 | 8.8292E-02 | -1.2119E-01 | 6.4765E-02 | 6.3679E-04 | -6.9669E-03 | 0 |
| 11 | -1.8241 | -1.0338E-01 | 1.181E-01 | -1.182E-01 | 1.0259E-01 | -6.1509E-02 | 2.2653E-02 | -3.4703E-03 |
| 12 | -0.98377 | -3.046E-01 | 1.0692E-01 | -3.4201E-02 | 8.7674E-03 | -1.5219E-03 | 1.6096E-04 | -7.814E-06 |
| 13 | -2.1556 | -1.5648E-01 | 7.2198E-02 | -2.2957E-02 | 4.6752E-03 | -5.8306E-04 | 4.0433E-05 | -1.1865E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
