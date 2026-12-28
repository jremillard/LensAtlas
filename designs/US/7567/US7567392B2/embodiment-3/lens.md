# Miniature camera lens, 3 elements, 5.21 mm, f/2.8

- lens: US7567392B2/embodiment-3
- source: US7567392B2
- example: Numerical Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 2.8
- half_field_deg: 31.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image capture lens and image capture
apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 5.21 mm at f/2.8, with a
half field of 31.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.345 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.945 | 1.21 | 1.583 / 59.5 | element 1, asphere |
| 2 | 5.123 | 0.36 | air | asphere |
| 3 | infinity | 0.78 | air | stop |
| 4 | -1.273 | 0.75 | 1.821 / 24.1 | element 2, asphere |
| 5 | -1.68 | 0.1 | air | asphere |
| 6 | 4.297 | 1.5 | 1.53 / 55.8 | element 3, asphere |
| 7 | 5.493 | 1.19 | air | asphere |
| 8 | infinity | 0.3 | 1.562 / 64.2 |  |
| 9 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7232 | 1.319E-02 | 3.715E-04 | 1.628E-03 | -3.596E-04 | 0 | 0 | 0 |
| 2 | 14.9398 | -1.597E-02 | -1.253E-02 | 7.217E-03 | -6.081E-03 | 0 | 0 | 0 |
| 4 | -0.6711 | -3.318E-02 | -5.75E-02 | 8.944E-02 | -2.374E-01 | 2.766E-01 | -1.448E-01 | -1.414E-03 |
| 5 | 0.1089 | -2.577E-02 | 3.76E-02 | -1.535E-02 | 5.219E-03 | 0 | 0 | 0 |
| 6 | -62.7112 | -1.118E-02 | 4.69E-03 | -5.659E-04 | 2.66E-05 | 0 | 0 | 0 |
| 7 | -29.9153 | -1.745E-02 | 4.289E-04 | 7.831E-05 | 5.032E-08 | 0 | 0 | 0 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 4 | 1.555E-05 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.21 | mm | 0.0208 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
