# Camera lens, 13 elements, 87.497 mm, f/1.86

- lens: US12800889B2/example-1
- source: US12800889B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.497
- f_number: 1.86
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 13 elements and 2 aspheric surfaces. The
focal length is 87.497 mm at f/1.86, with a half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.914 | 6.995 | 1.84666 / 23.8 | element 1 |
| 2 | 166.537 | 0.2 | air |  |
| 3 | 47.658 | 7.58 | 1.59319 / 67.9 | element 2 |
| 4 | 33336.213 | 2 | 1.84666 / 23.8 | element 3 |
| 5 | 30.363 | 2.896 | air |  |
| 6 | 40.058 | 5.343 | 1.59319 / 67.9 | element 4 |
| 7 | 165.681 | 2.675 | air |  |
| 8 | 362.425 | 3.014 | 1.945944 / 18 | element 5 |
| 9 | -100.065 | 1.1 | 1.85 / 27 | element 6 |
| 10 | 62.769 | 13.768 | air |  |
| 11 | infinity | 4.479 | air | stop |
| 12 | -39.802 | 1.1 | 1.72 / 43.6 | element 7 |
| 13 | 5040.621 | 0.2 | air |  |
| 14 | 65.807 | 6.882 | 1.6968 / 55.5 | element 8 |
| 15 | -83.001 | 7.355 | air |  |
| 16 | 254.149 | 7.21 | 1.7725 / 49.6 | element 9, asphere |
| 17 | -39.577 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | -60.083 | 16.479 | air |  |
| 19 | -412.223 | 4.304 | 1.84666 / 23.8 | element 11 |
| 20 | -59.324 | 1.6 | 1.48749 / 70.3 | element 12 |
| 21 | 87.613 | 8.473 | air | asphere |
| 22 | -37.483 | 1.6 | 1.834 / 37.2 | element 13 |
| 23 | -96.128 | 9.101276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.16377E-06 | 1.34984E-10 | -2.63295E-12 | 2.51738E-15 |
| 21 | 0 | -3.27383E-06 | -4.18982E-09 | 2.10935E-12 | -1.03143E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.497 | mm | 0.35 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.103 | mm | 0.0437 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 33.043). The patent means something else, or the number was misread.
