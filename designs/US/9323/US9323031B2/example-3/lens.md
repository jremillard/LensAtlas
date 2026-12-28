# Wide-angle lens, 7 elements, 2.1 mm, f/2.3

- lens: US9323031B2/example-3
- source: US9323031B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.3
- half_field_deg: 53.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.1 mm at f/2.3, with a half field of
53.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.1761 | 1 | 1.7433 / 49.33 | element 1, asphere |
| 2 | 3.7274 | 1.55 | air | asphere |
| 3 | 16.6239 | 0.7 | 1.71299 / 53.87 | element 2 |
| 4 | 2.6491 | 2.15 | air |  |
| 5 | 14.486 | 1.65 | 1.92286 / 18.9 | element 3 |
| 6 | -14.486 | 0.1 | air |  |
| 7 | 4.2133 | 0.83 | 1.95906 / 17.47 | element 4 |
| 8 | 2.4881 | 0.23 | air |  |
| 9 | 3.1921 | 3.24 | 1.48749 / 70.23 | element 5 |
| 10 | -3.1921 | 0.1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 4.8218 | 2.14 | 1.48749 / 70.23 | element 6 |
| 13 | -4.8218 | 0.14 | air |  |
| 14 | -3.2829 | 1.06 | 1.95906 / 17.47 | element 7 |
| 15 | -6.1898 | 0.5 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.102807E-02 | -5.731745E-05 | -1.842863E-04 | 8.880942E-06 | 1.865068E-06 | -6.438469E-07 | 5.024157E-08 |
| 2 | 0 | 1.483761E-02 | -1.804611E-03 | 1.057368E-03 | 8.661125E-06 | -4.482724E-05 | 1.939628E-05 | -3.994451E-06 |

| surface | A10 |
|---|---|
| 1 | 1.119831E-08 |
| 2 | -1.078121E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.58 | mm | 0.0103 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
