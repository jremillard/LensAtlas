# Camera lens, 11 elements, 18.4 mm, f/5.71

- lens: US12724252B2/example-4
- source: US12724252B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.71
- half_field_deg: 19.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 11 elements and 6 aspheric surfaces. The
focal length is 18.4 mm at f/5.71, with a half field of 19.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.626 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.036 | 1.2 | 1.69343 / 53.3 | element 1, asphere |
| 2 | 7.423 | 3.005 | air | asphere |
| 3 | 13.478 | 1 | 1.49782 / 82.57 | element 2 |
| 4 | 8.024 | 2.676 | 1.741855 / 43.59 | element 3 |
| 5 | 19 | 6.923 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 15.28 | 1.627 | 1.496997 / 81.61 | element 4 |
| 8 | -33.66 | 0.2 | air |  |
| 9 | 14.812 | 0.9 | 1.85 / 27.03 | element 5 |
| 10 | 8.658 | 1.596 | 1.90043 / 37.37 | element 6 |
| 11 | 17.168 | 1.207 | air |  |
| 12 | 41.24 | 2.803 | 1.496997 / 81.61 | element 7 |
| 13 | -7.645 | 0.9 | 1.587634 / 41.38 | element 8 |
| 14 | -37.583 | 0.5 | air |  |
| 15 | -447.785 | 1.941 | 1.531131 / 55.75 | element 9, asphere |
| 16 | -166.952 | 3.156 | air | asphere |
| 17 | -10.496 | 1.2 | 1.882023 / 37.22 | element 10, asphere |
| 18 | -18.856 | 5.855 | air | asphere |
| 19 | 162.352 | 3.705 | 1.90043 / 37.37 | element 11 |
| 20 | -78.975 | 8.610126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1 | -5.3759E-06 | -3.218E-07 | 1.9522E-09 | -3.2146E-12 |
| 2 | -0.308 | 2.461E-05 | -2.1145E-07 | -1.042E-08 | -1.1155E-10 |
| 15 | 0 | 2.4812E-04 | -1.1561E-05 | 6.9825E-07 | -8.7384E-09 |
| 16 | 0 | 3.225E-04 | -1.5148E-05 | 3.7657E-07 | -3.0591E-10 |
| 17 | 1 | 2.4715E-04 | -1.5123E-05 | 1.3715E-07 | -3.6625E-09 |
| 18 | 1 | 2.5191E-04 | -8.2472E-06 | 1.136E-07 | -3.958E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.607 | mm | 0.0344 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.626 deg | 19.626 | mm | 0.393 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.47276). The patent means something else, or the number was misread.
