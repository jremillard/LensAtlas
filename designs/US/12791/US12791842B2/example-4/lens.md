# Camera lens, 9 elements, 28.802 mm, f/2.86

- lens: US12791842B2/example-4
- source: US12791842B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.802
- f_number: 2.86
- half_field_deg: 37.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 9 elements and 3 aspheric surfaces. The focal length is
28.802 mm at f/2.86, with a half field of 37.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.036 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.60557 | 0.9 | 1.5927 / 35.27 | element 1 |
| 2 | 24.37821 | 0.3 | air |  |
| 3 | 21.3664 | 2.4 | 1.8485 / 43.79 | element 2 |
| 4 | -64.21743 | 0.1 | 1.56093 / 36.64 | element 3 |
| 5 | -64.21743 | 1 | air | asphere |
| 6 | infinity | 4.1 | air | stop |
| 7 | 48.57194 | 2.7 | 2.001 / 29.12 | element 4 |
| 8 | -16.54854 | 0.7 | 1.71736 / 29.57 | element 5 |
| 9 | 50.38696 | 3.8 | air |  |
| 10 | -11.12244 | 1 | 1.80809 / 22.74 | element 6 |
| 11 | -43.70934 | 0.2 | air |  |
| 12 | -628.97652 | 7 | 1.75501 / 51.15 | element 7 |
| 13 | -16.5602 | 4.3 | air | asphere |
| 14 | 326.4043 | 3.9 | 1.76802 / 49.23 | element 8 |
| 15 | -38.59856 | 4.4 | air | asphere |
| 16 | -23.79495 | 1 | 1.58144 / 40.98 | element 9 |
| 17 | -129.23419 | 9.782 | air |  |
| 18 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 19 | infinity | 0.859805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 4.6512 | 1.32957E-05 | 3.7189E-08 | 0 | 0 |
| 13 | -0.5677 | -1.05001E-05 | -8.81582E-08 | 4.96402E-10 | -7.84585E-13 |
| 15 | 0 | 1.632E-05 | 5.26856E-08 | -1.38087E-10 | 2.83555E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.802 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.86 | mm | 0.0144 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.036 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- Surface 13 is printed as κ = -0.5677; it is used as the conic constant K as it stands, because κ-1
  as the patent's formula requires gives an image height of 23.4 instead of 21.7 and a much worse
  image.
