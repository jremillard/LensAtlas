# Camera lens, 11 elements, 51.08 mm, f/1.86

- lens: US12386162B2/example-23
- source: US12386162B2
- example: Example 23, TABLE-US-00023 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.08
- f_number: 1.86
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 11 elements and 3 aspheric surfaces. The focal length is 51.08
mm at f/1.86, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.31571 | 2.5 | 1.6727 / 32.2 | element 1 |
| 2 | 167.47695 | 3.5 | 1.94595 / 18 | element 2 |
| 3 | 223.17328 | 4.121 | air |  |
| 4 | -82.0739 | 4 | 1.72916 / 54.6 | element 3 |
| 5 | -45.42951 | 0.1 | air |  |
| 6 | 38.12626 | 6 | 1.804 / 46.6 | element 4, asphere |
| 7 | -3600.2835 | 1.699 | air |  |
| 8 | 27.04928 | 5 | 1.59319 / 67.9 | element 5 |
| 9 | 41.33566 | 1.5 | 1.64769 / 33.7 | element 6 |
| 10 | 20.6876 | 5.718 | air |  |
| 11 | infinity | 12.216 | air | stop |
| 12 | -22.93194 | 2.5 | 1.497 / 81.6 | element 7 |
| 13 | -17.98615 | 0.5 | air |  |
| 14 | -17.23374 | 1.1 | 1.6727 / 32.2 | element 8 |
| 15 | -49.04852 | 1.5 | air |  |
| 16 | 279.7574 | 6 | 1.75501 / 51.2 | element 9, asphere |
| 17 | -26.0059 | 7.322 | air | asphere |
| 18 | -221.46549 | 2.5 | 1.94595 / 18 | element 10 |
| 19 | -230.39803 | 0 | air |  |
| 20 | infinity | 10.724 | air |  |
| 21 | -38.50025 | 1.9 | 1.64769 / 33.7 | element 11 |
| 22 | -110.45885 | 7 | air |  |
| 23 | infinity | 1.6 | 1.5168 / 63.9 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.19548E-06 | -9.73538E-10 | 3.0315E-12 | -5.31839E-15 |
| 16 | 0 | -1.22099E-06 | -9.91302E-09 | 8.68866E-11 | -1.19726E-13 |
| 17 | 0 | 5.66916E-06 | 2.7245E-09 | -8.54602E-12 | 1.63651E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.08 | mm | 0.204 | printed | TABLE-US-00023 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00023 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.0 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
