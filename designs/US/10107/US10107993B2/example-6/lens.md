# Wide-angle lens, 5 elements, 0.7 mm, f/1.99

- lens: US10107993B2/example-6
- source: US10107993B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 1.99
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 5 elements and 8 aspheric surfaces. The focal length is 0.7 mm at
f/1.99, with a half field of 110 degrees.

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
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 4.65 | 4 | air |  |
| 3 | 22.509 | 1.53 | 1.5255 / 55.2 | element 2, asphere |
| 4 | 1.311 | 1.73 | air | asphere |
| 5 | 5.104 | 2.54 | 1.61441 / 25.11 | element 3, asphere |
| 6 | -4.255 | 1.76 | air | asphere |
| 7 | infinity | 0.14 | air | stop |
| 8 | 3.151 | 1.69 | 1.5255 / 55.2 | element 4, asphere |
| 9 | -0.958 | 0.1 | air | asphere |
| 10 | -1.272 | 0.5 | 1.61441 / 25.11 | element 5, asphere |
| 11 | -2.703 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.54429 / 69.85 |  |
| 15 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.17385E-02 | -1.84005E-03 | 9.22521E-05 | -1.60746E-06 |
| 4 | -0.854 | 1.94426E-02 | -1.02794E-02 | 9.26569E-04 | -3.88434E-05 |
| 5 | 0 | -1.63411E-03 | 2.86964E-03 | -2.76546E-04 | 1.10422E-06 |
| 6 | 0 | 1.15753E-02 | 4.42631E-04 | -1.07688E-04 | 1.92305E-06 |
| 8 | 0 | -1.8244E-02 | -2.2523E-02 | -3.65954E-03 | -3.062E-02 |
| 9 | -0.711 | 1.21196E-01 | -1.0353E-01 | 2.30865E-02 | 7.89597E-04 |
| 10 | 0 | 4.36412E-02 | -1.18056E-01 | 9.29479E-03 | 5.84465E-02 |
| 11 | 0.732 | -1.28579E-02 | -2.29685E-02 | 1.53332E-02 | 2.95746E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 1.98 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
