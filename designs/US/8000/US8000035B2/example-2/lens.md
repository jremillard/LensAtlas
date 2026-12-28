# Camera lens, 12 elements, 24.7 mm, f/1.44

- lens: US8000035B2/example-2
- source: US8000035B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 1.44
- half_field_deg: 41.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for focusing". It has 12 elements and 2 aspheric surfaces. The focal length is 24.7 mm at f/1.44,
with a half field of 41.17 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72 | 2.6 | 1.804 / 46.57 | element 1 |
| 2 | 27.5 | 6.2 | air |  |
| 3 | 45 | 2.1 | 1.772499 / 49.6 | element 2 |
| 4 | 34.1 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 28.6 | 7.5 | air | asphere |
| 6 | 64.43 | 1.6 | 1.496999 / 81.54 | element 4 |
| 7 | 35.37 | 7.49 | air |  |
| 8 | 56.25 | 6.5 | 1.90366 / 31.31 | element 5 |
| 9 | -233.35 | 8.67 | air |  |
| 10 | -106.99 | 1.3 | 1.804 / 46.57 | element 6 |
| 11 | 86.24 | 0.2 | air |  |
| 12 | 35.91 | 7.54 | 1.816 / 46.62 | element 7 |
| 13 | -56.08 | 1.3 | 1.86074 / 23.06 | element 8 |
| 14 | -98.62 | 9.33 | air |  |
| 15 | infinity | 7 | air | stop |
| 16 | -20.59 | 1.3 | 1.84666 / 23.78 | element 9 |
| 17 | 48.93 | 6 | 1.79668 / 45.34 | element 10 |
| 18 | -51.58 | 2.37 | air | asphere |
| 19 | -941.51 | 5.07 | 1.804 / 46.57 | element 11 |
| 20 | -37.73 | 0.2 | air |  |
| 21 | -70.87 | 4.92 | 1.804 / 46.57 | element 12 |
| 22 | -30.78 | 38.093242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1 | -4.5738E-07 | -8.8294E-09 | 2.2995E-11 | -4.3579E-14 | 2.4662E-17 |
| 18 | 0.0192 | 1.7173E-05 | 1.8979E-08 | -3.9056E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.1 | mm | 0.152 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.17 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 21.1198): the printed height is that without distortion.
