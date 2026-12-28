# Miniature camera lens, 3 elements, 3.59 mm, f/2.8

- lens: US7692874B2/example-6
- source: US7692874B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.8
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Wide-angle optical system and
imaging apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is
3.59 mm at f/2.8, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | 2.745 | 1.25 | 1.53071 / 55.69 | element 1, asphere |
| 3 | -2.086 | 0.28 | air | asphere |
| 4 | -0.972 | 0.62 | 1.63493 / 23.9 | element 2, asphere |
| 5 | -1.6 | 0.29 | air | asphere |
| 6 | 1.711 | 0.96 | 1.53071 / 55.69 | element 3, asphere |
| 7 | 1.307 | 0.8 | air | asphere |
| 8 | infinity | 0.55 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -5 | -3.65347E-03 | -2.48862E-02 | -2.20502E-02 |
| 3 | -5 | -9.48178E-02 | -4.58479E-03 | 0 |
| 4 | -2.831 | 2.18773E-02 | 2.63702E-02 | 0 |
| 5 | -0.91 | 1.05916E-01 | 1.59999E-02 | 6.98342E-04 |
| 6 | -5 | -5.524E-02 | 3.02948E-03 | 0 |
| 7 | -3.786 | -3.16572E-02 | 4.68703E-03 | -4.22895E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.47 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
