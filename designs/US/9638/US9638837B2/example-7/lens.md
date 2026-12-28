# Miniature camera lens, 5 elements, 2.91 mm, f/2.42

- lens: US9638837B2/example-7
- source: US9638837B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.42
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens including a lens with
convex surfaces facing each of an object and an image side". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.91 mm at f/2.42, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.131 | 0.4 | 1.544 / 55.57 | element 1, asphere |
| 3 | -7.72 | 0.024 | air | asphere |
| 4 | 10.365 | 0.182 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.592 | 0.235 | air | asphere |
| 6 | 60.869 | 0.275 | 1.544 / 55.57 | element 3, asphere |
| 7 | -7.456 | 0.3 | air | asphere |
| 8 | -2.576 | 0.331 | 1.544 / 55.57 | element 4, asphere |
| 9 | -3.018 | 0.201 | air | asphere |
| 10 | 1.336 | 0.567 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.008 | 0.22 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.94 | 1.49E-01 | -1.08E-01 | 5.608E-01 | -1.782E+00 | 8.073E-01 | 0 | 0 |
| 3 | 0 | 3.444E-01 | -8.438E-01 | -1.182E-01 | 1.339E+00 | -1.398E+00 | 0 | 0 |
| 4 | -30.15 | 3.008E-01 | -3.406E-01 | -9.407E-01 | 1.467E+00 | 1.359E+00 | -9.59E-01 | 0 |
| 5 | 0 | 1.254E-02 | 5.621E-01 | -1.032E+00 | 9.258E-01 | 6.297E-01 | 5.729E-01 | 0 |
| 6 | 0 | -2.189E-01 | 2.45E-01 | 1.611E-01 | 8.196E-01 | -1.308E+00 | 1.48E+00 | 0 |
| 7 | 63.62 | -2.013E-01 | 1.032E-01 | 1.849E-01 | -4.426E-01 | 6.357E-01 | 9.809E-01 | 0 |
| 8 | -3.199 | 1.979E-01 | -7.684E-01 | 5.594E-01 | -3.687E-01 | -1.494E-01 | 2.43E-01 | -9.787E-01 |
| 9 | 1.959 | 7.999E-03 | 9.977E-02 | -1.902E-01 | 2.998E-02 | 1.715E-02 | 1.084E-02 | -2.096E-02 |
| 10 | -9.981 | -2.422E-01 | 1.11E-01 | -9.081E-03 | -6.33E-03 | -2.438E-03 | 2.556E-04 | 3.498E-04 |
| 11 | -4.785 | -1.629E-01 | 8.434E-02 | -3.193E-02 | 5.759E-03 | -7.46E-05 | -1.286E-04 | 8.32E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.84 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.8 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
