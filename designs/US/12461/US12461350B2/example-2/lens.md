# Camera lens, 15 elements, 51.6 mm, f/1.24

- lens: US12461350B2/example-2
- source: US12461350B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.24
- half_field_deg: 22.58
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 15 elements and 3 aspheric surfaces. The focal length
is 51.6 mm at f/1.24, with a half field of 22.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.583 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.8623 | 5.211 | 2.001 / 29.13 | element 1 |
| 2 | 138.271 | 1.8 | 1.55298 / 55.07 | element 2 |
| 3 | 35.2147 | 14.204 | air |  |
| 4 | -56.4164 | 1.8 | 1.64769 / 33.72 | element 3 |
| 5 | 42.2627 | 9.885 | 1.63714 / 56.86 | element 4 |
| 6 | -269.5616 | 0.5 | air |  |
| 7 | 69.2733 | 9.599 | 1.95375 / 32.32 | element 5 |
| 8 | -96.1459 | 0.5 | air | asphere |
| 9 | 133.428 | 8.609 | 1.59319 / 67.9 | element 6 |
| 10 | -53.5018 | 1.8 | 1.64769 / 33.72 | element 7 |
| 11 | 58.9696 | 6.145 | air |  |
| 12 | infinity | 11.577 | air | stop |
| 13 | -37.1909 | 1.8 | 1.673 / 38.26 | element 8 |
| 14 | 39.918 | 10.952 | 1.59319 / 67.9 | element 9 |
| 15 | -61.784 | 0.5 | air |  |
| 16 | 123.2846 | 5.659 | 1.618 / 63.34 | element 10 |
| 17 | -134.7233 | 0.5 | air |  |
| 18 | 65.627 | 8.008 | 1.95375 / 32.32 | element 11 |
| 19 | -76.1216 | 0.502 | air | asphere |
| 20 | -335.5834 | 4.088 | 1.59319 / 67.9 | element 12 |
| 21 | -70.6496 | 1.8 | 1.6727 / 32.18 | element 13 |
| 22 | 38.455 | 4.442 | air |  |
| 23 | 140.9519 | 6.914 | 2.001 / 29.13 | element 14 |
| 24 | -53.718 | 10 | 1.80301 / 25.53 | element 15 |
| 25 | 100 | 17.712249 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.16792E-06 | -2.18663E-10 | -1.78234E-14 | 4.83434E-17 | 0 |
| 19 | 0 | 2.78589E-06 | -1.06124E-09 | 2.54341E-14 | 3.50151E-16 | 0 |
| 25 | 0 | 2.6143E-06 | 3.09967E-10 | 1.07675E-11 | -2.35294E-14 | 2.6436E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.799 | mm | 0.0712 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.583 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 17.7122): patent's BF 17.799 contradicts its own TL 144.475
  (spaces sum to 126.795); groups reproduce the printed 60.233 and 299.363, paraxial focus is
  17.712.
