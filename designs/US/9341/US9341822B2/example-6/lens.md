# Miniature camera lens, 6 elements, 4.59 mm, f/2.3

- lens: US9341822B2/example-6
- source: US9341822B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: 2.3
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.59 mm at f/2.3, with a half field of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.394 | 0.324 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.506 | 0.078 | air | stop, asphere |
| 3 | 2.498 | 0.778 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -4.033 | 0.03 | air | asphere |
| 5 | 9.929 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 2.749 | 0.751 | air | asphere |
| 7 | -1.844 | 0.401 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.669 | 0.232 | air | asphere |
| 9 | 2.58 | 0.688 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.218 | 0.581 | air | asphere |
| 11 | -2.659 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -4.576 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.646 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.447E-02 | 2.499E-03 | -7.205E-02 | 4.892E-02 | -5.711E-04 | -1.577E-02 | 5.19E-03 |
| 2 | 0 | -6.909E-02 | -9.439E-02 | -1.939E-02 | 2.926E-02 | 5.104E-02 | -5.806E-02 | 1.51E-02 |
| 3 | 0 | 2.859E-02 | -5.882E-02 | 3.748E-03 | 1.056E-02 | 1.872E-02 | -1.482E-02 | -1.925E-03 |
| 4 | 0 | 8.676E-03 | -2.236E-03 | 5.505E-03 | -1.88E-02 | 3.832E-03 | -7.443E-04 | -4.898E-04 |
| 5 | 0 | -1.455E-01 | 2.401E-02 | -6.875E-03 | 5.477E-04 | 1.407E-02 | -8.432E-03 | 1.879E-03 |
| 6 | 0 | -1.253E-01 | 2.536E-02 | 1.986E-03 | -3.142E-04 | -7.558E-03 | 7.643E-03 | -1.722E-03 |
| 7 | 0 | 1.443E-01 | -1.142E-01 | 8.684E-02 | -7.662E-02 | 4.838E-02 | -2.309E-02 | 4.006E-03 |
| 8 | 0 | 3.238E-02 | 2.005E-02 | -4.774E-03 | 3.102E-03 | -5.191E-03 | 2.182E-03 | 1.113E-04 |
| 9 | 0 | -1.806E-01 | 3.29E-02 | 2.012E-03 | -8.917E-03 | 1.206E-03 | 2.038E-04 | -2.055E-05 |
| 10 | 0 | -1.786E-01 | 4.41E-02 | -1.25E-02 | 1.273E-03 | 2.399E-04 | -7.472E-05 | 5.332E-06 |
| 11 | 0 | -1.867E-02 | 1.627E-02 | -2.858E-03 | 4.966E-04 | -7.39E-05 | 2.9E-06 | 2.802E-07 |
| 12 | 0 | -1.489E-02 | 2.173E-02 | -5.825E-03 | 5.278E-04 | 2.004E-05 | -6.555E-06 | 3.081E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
