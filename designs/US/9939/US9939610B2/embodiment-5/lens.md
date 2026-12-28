# Wide-angle lens, 5 elements, 1.976 mm, f/2.04

- lens: US9939610B2/embodiment-5
- source: US9939610B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.976
- f_number: 2.04
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 5 aspheric surfaces. The
focal length is 1.976 mm at f/2.04, with a half field of 72 degrees.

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
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.5336 / 56.2 | element 1 |
| 2 | 3.0558 | 0.83 | air |  |
| 3 | 3.7993 | 0.7 | 1.5336 / 56.2 | element 2, asphere |
| 4 | 1.3838 | 1.3641 | air | asphere |
| 5 | 12.8123 | 1.9999 | 1.92286 / 20.9 | element 3 |
| 6 | -6.6751 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.1977 | 0.7 | 1.6345 / 23.9 | element 4, asphere |
| 9 | 0.8338 | 2.4356 | 1.5336 / 56.2 | element 5, asphere |
| 10 | -2.5671 | 3.1286 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.8734 | -1.03518E-02 | -9.45778E-07 | 0 | 0 | 0 |
| 4 | -0.619061 | -1.62111E-02 | -1.68129E-03 | 0 | 0 | 0 |
| 8 | -4.34843 | -3.85851E-03 | 9.10721E-03 | -6.69302E-03 | 1.93123E-03 | 0 |
| 9 | -0.790837 | -1.01176E-01 | -3.87581E-02 | 5.24043E-02 | -2.98829E-02 | 5.75267E-03 |
| 10 | -4.14903 | -1.26985E-02 | 2.39974E-03 | 5.48453E-04 | -3.7794E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.976 | mm | 0.0079 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.0 deg | 2.2309 | mm | 0.0446 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
