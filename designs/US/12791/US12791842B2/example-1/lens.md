# Camera lens, 9 elements, 28.819 mm, f/2.87

- lens: US12791842B2/example-1
- source: US12791842B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.819
- f_number: 2.87
- half_field_deg: 37.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 9 elements and 3 aspheric surfaces. The focal length is
28.819 mm at f/2.87, with a half field of 37.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.317 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.48802 | 0.7 | 1.5927 / 35.27 | element 1 |
| 2 | 11.61464 | 3.1 | 1.85135 / 40.13 | element 2 |
| 3 | 561.56916 | 1 | air | asphere |
| 4 | infinity | 3.85 | air | stop |
| 5 | 35.5 | 2.5 | 2.001 / 29.12 | element 3 |
| 6 | -14.64116 | 0.7 | 1.72825 / 28.38 | element 4 |
| 7 | 30.24772 | 3.95 | air |  |
| 8 | -9.76003 | 0.9 | 1.84666 / 23.8 | element 5 |
| 9 | -30.93498 | 0.2 | air |  |
| 10 | infinity | 6.3 | 1.7725 / 49.62 | element 6 |
| 11 | -17.91507 | 0.1 | 1.56093 / 36.64 | element 7 |
| 12 | -17 | 4.3 | air | asphere |
| 13 | 414.76419 | 5.1 | 1.80139 / 45.46 | element 8 |
| 14 | -27.47335 | 3.7 | air | asphere |
| 15 | -34 | 1.1 | 1.6727 / 32.19 | element 9 |
| 16 | 500 | 10.04 | air |  |
| 17 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.859803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.25556E-05 | 1.12657E-07 | 0 | -5E-12 | 0 |
| 12 | 0 | 2.167E-05 | -5.98193E-08 | 8.7925E-10 | -1.62238E-12 | 4.0802E-15 |
| 14 | 0 | 1.90302E-05 | 5.11786E-08 | -1.22839E-10 | 1.54556E-13 | -5.3811E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.819 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.86 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.317 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
