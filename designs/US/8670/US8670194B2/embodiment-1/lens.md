# Camera lens, 7 elements, 14.546 mm, f/2.52

- lens: US8670194B2/embodiment-1
- source: US8670194B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.546
- f_number: 2.52
- half_field_deg: 37.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Single focal length lens system,
interchangeable lens apparatus and camera system". It has 7 elements and 5 aspheric surfaces. The
focal length is 14.546 mm at f/2.52, with a half field of 37.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8597 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.1369 | 0.7 | 1.58332 / 59.1 | element 1, asphere |
| 2 | 9.1393 | 1.5825 | air | asphere |
| 3 | 14.9173 | 1.73 | 1.91082 / 35.2 | element 2 |
| 4 | 408.0238 | 1.863 | air |  |
| 5 | infinity | 3.2838 | air | stop |
| 6 | infinity | 1.6496 | air |  |
| 7 | -5.7312 | 0.5 | 1.84666 / 23.8 | element 3 |
| 8 | -35 | 0.01 | 1.56732 / 42.8 | element 4 |
| 9 | -35 | 2.83 | 1.883 / 40.8 | element 5 |
| 10 | -8.3519 | 0.2 | air |  |
| 11 | 25.0833 | 4.58 | 1.5825 / 59.4 | element 6, asphere |
| 12 | -10.86 | 1.45 | air | asphere |
| 13 | -611.6969 | 0.8 | 1.684 / 31.3 | element 7 |
| 14 | 44.6801 | 16.139818 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.85E-05 | 1.82E-06 | -9.53E-08 | 1.88E-09 | -1.12E-11 |
| 2 | 0 | -1.3E-04 | -6.84E-07 | -3.09E-08 | -2.92E-09 | 9.26E-11 |
| 11 | 0 | -1.88E-05 | -7.59E-07 | 2.03E-08 | -1.45E-10 | 0 |
| 12 | 0 | 2.69E-04 | -4.5E-06 | 1.05E-07 | -1.05E-09 | 4.67E-12 |
| 14 | 0 | -9.05E-05 | 4.19E-06 | -8.41E-08 | 9.16E-10 | -4.09E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.5457 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.1399 | mm | 0.0646 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.8597 deg | 10.2 | mm | 0.204 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
