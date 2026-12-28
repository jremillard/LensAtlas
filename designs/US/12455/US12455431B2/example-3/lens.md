# Wide-angle lens, 8 elements, 6.795 mm, f/2.88

- lens: US12455431B2/example-3
- source: US12455431B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.795
- f_number: 2.88
- half_field_deg: 49.29
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image capturing
apparatus including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.795
mm at f/2.88, with a half field of 49.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.289 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.089 | 0.4 | 1.8061 / 33.3 | element 1 |
| 2 | 3.222 | 2.8 | air |  |
| 3 | -7.163 | 0.35 | 1.51742 / 52.2 | element 2 |
| 4 | 6.932 | 1.53 | 1.95375 / 32.3 | element 3 |
| 5 | -10.766 | 0.81 | air |  |
| 6 | infinity | 0.96 | air | stop |
| 7 | 9.525 | 2.36 | 1.4971 / 81.6 | element 4, asphere |
| 8 | -10.752 | 0.11 | air | asphere |
| 9 | -10.304 | 0.35 | 1.80809 / 22.8 | element 5 |
| 10 | 10.304 | 0.28 | air |  |
| 11 | 7.838 | 1.66 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -9.229 | 1.81 | air | asphere |
| 13 | -37.501 | 0.4 | 1.80809 / 22.8 | element 7 |
| 14 | 15.368 | 2.24 | air |  |
| 15 | 27.898 | 2.41 | 1.6355 / 23.9 | element 8, asphere |
| 16 | -42.069 | 0.5 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.71 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -2.51395E-03 | 2.21434E-04 | -1.51537E-04 | 2.79256E-05 | -2.99479E-06 | 0 |
| 8 | 0 | -1.50953E-02 | 1.69573E-03 | -1.22171E-04 | 0 | 0 | 0 |
| 11 | 0 | -7.10328E-03 | 5.30705E-04 | -1.37005E-05 | -3.50415E-07 | 0 | 0 |
| 12 | 0 | 8.78035E-04 | -2.63596E-04 | 3.43946E-05 | -1.28653E-06 | 0 | 0 |
| 15 | 0 | 1.69451E-03 | -1.75727E-04 | 9.58955E-06 | -2.69538E-07 | 3.89994E-09 | -2.32853E-11 |
| 16 | 0 | 2.18456E-03 | -1.87718E-04 | 6.93398E-06 | -1.15675E-07 | 7.1819E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.795 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.289 deg | 6.47 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 3.08639): printed BF 3.07 is the table distance to the image
  (3.069 in air); paraxial focus of the rounded prescription is 3.086.
