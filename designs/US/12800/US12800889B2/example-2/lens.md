# Camera lens, 13 elements, 87.387 mm, f/1.86

- lens: US12800889B2/example-2
- source: US12800889B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.387
- f_number: 1.86
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 13 elements and 2 aspheric surfaces. The
focal length is 87.387 mm at f/1.86, with a half field of 21.6 degrees.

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
| 1 | 48.237 | 6.84 | 1.84666 / 23.8 | element 1 |
| 2 | 176.058 | 0.201 | air |  |
| 3 | 47.311 | 7.706 | 1.59319 / 67.9 | element 2 |
| 4 | -10977.113 | 2 | 1.84666 / 23.8 | element 3 |
| 5 | 30.989 | 2.743 | air |  |
| 6 | 40.022 | 5.341 | 1.59319 / 67.9 | element 4 |
| 7 | 158.515 | 2.6 | air |  |
| 8 | 288.236 | 3.092 | 1.945944 / 18 | element 5 |
| 9 | -101.965 | 1.1 | 1.85 / 27 | element 6 |
| 10 | 58.937 | 13.859 | air |  |
| 11 | infinity | 4.529 | air | stop |
| 12 | -38.826 | 1.1 | 1.72 / 43.6 | element 7 |
| 13 | 1908 | 0.2 | air |  |
| 14 | 63.919 | 7.36 | 1.6968 / 55.5 | element 8 |
| 15 | -78.285 | 6.736 | air |  |
| 16 | 305.745 | 7.228 | 1.7725 / 49.6 | element 9, asphere |
| 17 | -38.87 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | -58.392 | 16.744 | air |  |
| 19 | -329.356 | 4.313 | 1.84666 / 23.8 | element 11 |
| 20 | -57.876 | 1.6 | 1.48749 / 70.3 | element 12 |
| 21 | 88.263 | 8.353 | air | asphere |
| 22 | -38.199 | 1.6 | 1.834 / 37.2 | element 13 |
| 23 | -96.156 | 9.104066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.42907E-06 | 2.27606E-10 | -3.87693E-12 | 4.36472E-15 |
| 21 | 0 | -3.09349E-06 | -4.12964E-09 | 3.11255E-12 | -9.85811E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.387 | mm | 0.35 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.106 | mm | 0.0437 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 33.2654). The patent means something else, or the number was misread.
