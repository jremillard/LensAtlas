# Wide-angle lens, 16 elements, 25.028 mm, f/2.58

- lens: US12754396B2/example-2
- source: US12754396B2
- example: Example 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.028
- f_number: 2.58
- half_field_deg: 48.57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 16 elements and 7 aspheric
surfaces. The focal length is 25.028 mm at f/2.58, with a half field of 48.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.5653 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.4798 | 1.9 | 1.72916 / 54.7 | element 1 |
| 2 | 17.7977 | 5.1626 | air |  |
| 3 | 19.5569 | 1.4075 | 1.51633 / 64.1 | element 2, asphere |
| 4 | 14.4083 | 11.8338 | air | asphere |
| 5 | -104.6011 | 1.215 | 1.497 / 81.6 | element 3 |
| 6 | 47.102 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 47.102 | 4.786 | 1.80518 / 25.5 | element 5 |
| 8 | 542.229 | 6.3193 | air |  |
| 9 | -19.6495 | 1.1 | 1.92286 / 20.9 | element 6 |
| 10 | -35.5397 | 0.35 | air |  |
| 11 | 85.8125 | 7.9722 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -46.7702 | 0.9356 | air | asphere |
| 13 | 40.5856 | 1.1 | 1.8061 / 33.3 | element 8 |
| 14 | 20.6395 | 0.01 | 1.56732 / 42.8 | element 9 |
| 15 | 20.6395 | 8.1458 | 1.55032 / 75.5 | element 10 |
| 16 | -27.683 | 3.6304 | air |  |
| 17 | infinity | 3.4763 | air | stop |
| 18 | 254.3544 | 2.817 | 1.98612 / 16.5 | element 11 |
| 19 | -64.6254 | 0.4096 | air |  |
| 20 | -53.8755 | 1.5506 | 1.68948 / 31 | element 12, asphere |
| 21 | 35.267 | 10.7609 | air | asphere |
| 22 | 85.0306 | 7.3267 | 1.5941 / 60.5 | element 13 |
| 23 | -29.7123 | 5.8852 | air |  |
| 24 | -38.4317 | 1.1 | 1.85451 / 25.2 | element 14 |
| 25 | 45.2517 | 0.01 | 1.56732 / 42.8 | element 15 |
| 26 | 45.2517 | 6.7895 | 1.51633 / 64.1 | element 16 |
| 27 | -44.32 | 16.1959 | air | asphere |
| 28 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 9.54293E-06 | -1.64489E-07 | 3.04689E-10 | -5.63399E-13 | 0 |
| 4 | -1.10056 | 4.20301E-05 | -1.90745E-07 | 4.02908E-10 | -1.26027E-12 | 6.23089E-16 |
| 11 | 0 | 1.9076E-05 | 4.03766E-08 | 2.0266E-11 | -4.20963E-13 | 1.91389E-16 |
| 12 | 0 | 2.54671E-05 | 6.21091E-08 | 1.85956E-11 | 7.07399E-13 | -3.75896E-15 |
| 20 | 0 | 1.2334E-05 | -1.71693E-07 | 1.4013E-09 | -4.63411E-12 | 0 |
| 21 | 0 | 1.83635E-05 | -1.65064E-07 | 1.266E-09 | -3.91893E-12 | 0 |
| 27 | 0 | 1.81562E-05 | 8.31766E-11 | 1.93659E-11 | -2.45165E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.0279 | mm | 0.1 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 18.9959 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.5653 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
