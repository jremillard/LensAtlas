# Wide-angle lens, 17 elements, 22.7 mm, f/2.92

- lens: US11314066B2/example-4
- source: US11314066B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.7
- f_number: 2.92
- half_field_deg: 45.89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NIKON CORPORATION from the patent "Variable magnification optical system,
optical apparatus, and method for producing variable magnification optical system". It has 17
elements and 3 aspheric surfaces. The focal length is 22.7 mm at f/2.92, with a half field of 45.89
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.89 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1059.3029 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 88.2318 | 6.929 | 1.90265 / 35.72 | element 2 |
| 3 | 403.3118 | 0.2 | air |  |
| 4 | 87.3429 | 6.677 | 1.816 / 46.59 | element 3 |
| 5 | 899.1448 | 2 | air |  |
| 6 | 145.1405 | 1 | 1.816 / 46.59 | element 4, asphere |
| 7 | 21.3498 | 7.013 | air |  |
| 8 | -93.6905 | 1 | 1.7725 / 49.62 | element 5 |
| 9 | 52.8889 | 0.2 | air |  |
| 10 | 40.8152 | 5.067 | 1.80518 / 25.45 | element 6 |
| 11 | -74.961 | 1.472 | air |  |
| 12 | -36.2791 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 404.7262 | 2.056 | 2.00069 / 25.46 | element 8 |
| 14 | -319.9567 | 29.544 | air |  |
| 15 | infinity | 0.2 | air | stop |
| 16 | 88.2548 | 3.685 | 1.804 / 46.6 | element 9 |
| 17 | -54.7142 | 1.284 | air |  |
| 18 | -30.7175 | 1 | 1.68893 / 31.16 | element 10 |
| 19 | -74.0526 | 0.2 | air |  |
| 20 | 56.5407 | 4.903 | 1.71999 / 50.27 | element 11 |
| 21 | -44.361 | 4.918 | air |  |
| 22 | -36.9664 | 1 | 1.72342 / 38.03 | element 12 |
| 23 | 80.5817 | 6.941 | air |  |
| 24 | 573.8232 | 6.525 | 1.59349 / 67 | element 13 |
| 25 | -22.0116 | 1 | 1.71736 / 29.57 | element 14 |
| 26 | -42.4849 | 12.867 | air |  |
| 27 | 50.537 | 6.205 | 1.55332 / 71.68 | element 15 |
| 28 | -153.3313 | 7.757 | air | asphere |
| 29 | -95.1749 | 3.228 | 1.59551 / 39.21 | element 16, asphere |
| 30 | 84.3183 | 7.544 | air |  |
| 31 | 40.566 | 7.785 | 1.59551 / 39.21 | element 17 |
| 32 | 180.717 | 13.254842 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.07708E-06 | -2.41884E-09 | 5.80958E-12 | -5.587E-15 |
| 28 | 0 | 2.10709E-06 | 4.40633E-09 | -1.52762E-11 | 2.31569E-14 |
| 29 | 0 | -6.15448E-06 | 7.32819E-09 | -2.45254E-11 | 3.72863E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.7 | mm | 0.0908 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.25 | mm | 0.053 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.89 deg | 19.23 | mm | 0.385 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
