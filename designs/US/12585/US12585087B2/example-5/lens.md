# Wide-angle lens, 8 elements, 5.95 mm, f/2.8

- lens: US12585087B2/example-5
- source: US12585087B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.95
- f_number: 2.8
- half_field_deg: 52.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 8 elements and 16 aspheric surfaces. The focal length is 5.95 mm at
f/2.8, with a half field of 52.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.407 | 0.65 | 1.5439 / 56 | element 1, asphere |
| 2 | -5.451 | 0.1 | air | asphere |
| 3 | -10.786 | 0.6 | 1.5316 / 55.8 | element 2, asphere |
| 4 | 98.794 | 0.33 | air | asphere |
| 5 | 2.485 | 0.5 | 1.5316 / 55.8 | element 3, asphere |
| 6 | 2.515 | 0.62 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 12.199 | 1.29 | 1.5316 / 55.8 | element 4, asphere |
| 9 | -4.975 | 0.26 | air | asphere |
| 10 | -9.899 | 1.05 | 1.5439 / 56 | element 5, asphere |
| 11 | -5.017 | 0.53 | air | asphere |
| 12 | -2.532 | 0.5 | 1.6707 / 19.3 | element 6, asphere |
| 13 | -4.875 | 0.52 | air | asphere |
| 14 | 21.739 | 1.01 | 1.5439 / 56 | element 7, asphere |
| 15 | -2.631 | 0.18 | air | asphere |
| 16 | 5.114 | 1.1 | 1.5439 / 56 | element 8, asphere |
| 17 | 1.629 | 1.01 | air | asphere |
| 18 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.7366E-03 | -3.86975E-04 | 1.04575E-05 | 0 | 0 |
| 2 | 0 | 2.31772E-02 | -1.79562E-03 | 6.76999E-05 | 0 | 0 |
| 3 | 0 | 3.11776E-02 | -1.95264E-03 | 4.93023E-05 | 0 | 0 |
| 4 | 0 | 2.14908E-02 | -8.3059E-04 | -7.86853E-05 | 0 | 0 |
| 5 | 0 | -4.45087E-03 | 7.94719E-04 | -1.36434E-03 | 0 | 0 |
| 6 | 0 | -1.28146E-03 | 3.52976E-03 | -1.40989E-03 | 0 | 0 |
| 8 | 0 | -1.54143E-03 | -4.85062E-04 | -2.88392E-04 | -1.06599E-05 | 0 |
| 9 | 0 | -2.69867E-02 | 2.264E-03 | 1.1741E-04 | -1.252E-04 | 0 |
| 10 | 0 | -3.4985E-02 | 2.55543E-03 | 0 | 0 | 0 |
| 11 | 0 | -2.44834E-02 | -5.41931E-04 | 0 | 0 | 0 |
| 12 | 0 | -1.40846E-02 | 5.39612E-03 | -1.65705E-04 | 0 | 0 |
| 13 | 0 | -2.15427E-02 | 5.03438E-03 | -2.49745E-04 | 0 | 0 |
| 14 | 0 | 1.07811E-02 | -1.34715E-03 | 1.54898E-05 | 0 | 0 |
| 15 | -5.62876 | 3.33588E-02 | -4.02479E-03 | 1.98832E-04 | -3.9212E-06 | 0 |
| 16 | -2.8155 | -1.21176E-02 | -1.84103E-04 | 9.57561E-05 | -5.21006E-06 | 8.6169E-08 |
| 17 | -4.50949 | -7.94993E-03 | 5.20856E-04 | -2.59464E-05 | 6.93402E-07 | -7.59255E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.95 | mm | 0.0238 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.47 | mm | 0.00988 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.98 deg | 7.89 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 2.4586): the table gives 1.01+0.40/1.51633+1.20 = 2.47 to the
  printed image plane; the paraxial focus is 0.015 mm short of it (rounding of the data).
