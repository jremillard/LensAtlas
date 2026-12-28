# Miniature camera lens, 6 elements, 4.234 mm, f/2.18

- lens: US10935757B2/embodiment-2
- source: US10935757B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.234
- f_number: 2.18
- half_field_deg: 42.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.234 mm at f/2.18, with a half field
of 42.76 degrees.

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
- Half field: 42.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.917 | 0.54 | 1.545 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 41.544 | 0.037 | air | 2 in the patent, asphere |
| 4 | 5.789 | 0.23 | 1.671 / 19.243 | 3 in the patent, element 2, asphere |
| 5 | 3.1 | 0.34 | air | 4 in the patent, asphere |
| 6 | -8.553 | 0.23 | 1.893 / 20.362 | 5 in the patent, element 3, asphere |
| 7 | -19.987 | 0.128 | air | 6 in the patent, asphere |
| 8 | 10.279 | 0.505 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | 14.029 | 0.494 | air | 8 in the patent, asphere |
| 10 | 23.284 | 0.586 | 1.713 / 53.867 | 9 in the patent, element 5, asphere |
| 11 | -2.76 | 1.005 | air | 10 in the patent, asphere |
| 12 | -1.704 | 0.26 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 7.549 | 0.115 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.058709 | -4.042E-03 | -1.5129E-03 | -2.7674E-02 | 1.5383E-02 | 3.1775E-04 | -9.8628E-03 | 0 |
| 3 | 0 | 3.0023E-03 | -3.3873E-02 | 2.6413E-04 | -2.8354E-03 | 1.1868E-03 | 8.6327E-04 | -3.2509E-03 |
| 4 | 9.0278 | -3.4201E-03 | -1.3846E-02 | 1.05E-02 | 6.7169E-03 | 8.2228E-04 | -5.7107E-04 | -9.6313E-04 |
| 5 | 1.2071 | -1.3025E-02 | -1.092E-02 | 3.333E-03 | 3.0292E-03 | -6.8027E-04 | -1.2793E-03 | -2.1485E-03 |
| 6 | -18.751 | -1.2946E-02 | -2.3753E-02 | 4.2495E-04 | 7.9711E-04 | -8.4163E-04 | 4.2506E-04 | 9.7202E-04 |
| 7 | 137.21 | -1.5906E-02 | 2.228E-02 | 3.809E-03 | 3.4052E-04 | 7.0922E-04 | 4.2633E-04 | 5.788E-04 |
| 8 | -378.05 | -1.0403E-01 | 4.5053E-02 | -1.697E-03 | -1.2095E-03 | 9.9424E-04 | -3.4534E-05 | -3.1862E-04 |
| 9 | -388.18 | -1.0366E-01 | 1.6026E-02 | -8.5733E-03 | 3.6033E-03 | -6.1182E-04 | -2.57E-05 | 1.092E-04 |
| 10 | 113.75 | -1.4531E-02 | -1.3246E-03 | -1.74E-03 | 2.9556E-04 | -1.9435E-05 | 1.885E-06 | 5.8568E-07 |
| 11 | -0.35907 | 2.7172E-02 | 2.2227E-03 | -1.5967E-03 | 1.7407E-04 | 2.2409E-05 | -5.385E-06 | 2.104E-07 |
| 12 | -3.4828 | -3.537E-02 | 6.3416E-03 | 3.1489E-04 | -8.1942E-05 | -5.2808E-06 | 1.1899E-06 | -3.9062E-08 |
| 13 | 4.6861 | -3.0331E-02 | 3.4145E-03 | -2.8746E-04 | 1.2954E-06 | 1.5296E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.234 | mm | 0.0169 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
