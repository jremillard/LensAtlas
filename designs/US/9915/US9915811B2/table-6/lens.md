# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-6
- source: US9915811B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 43.87
- f_number: 4.6
- half_field_deg: 45.3 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 43.87 mm at f/4.6, with a half field of 45.3 to 32.3 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d24 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | 45.3 | 25.085 | 4.92 | 23.413 | 65.854235 |
| 2 | 35 | 4.6 | 38.8 | 15.485 | 10.001 | 15.564 | 73.703011 |
| 3 | 43.87 | 4.6 | 32.3 | 7.751 | 17.329 | 5.816 | 83.451193 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.831 | 3.12 | 1.7859 / 44.2 | element 1 |
| 2 | 27.2 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 22.911 | 8.05 | air | asphere |
| 4 | 52.344 | 1.65 | 1.755 / 52.3 | element 2 |
| 5 | 29.769 | 9.28 | air |  |
| 6 | -72.757 | 2 | 1.618 / 63.4 | element 3 |
| 7 | 45.461 | 5.29 | air |  |
| 8 | 52.269 | 8.64 | 1.56732 / 42.8 | element 4 |
| 9 | -95.077 | d9 | air |  |
| 10 | 53.398 | 3.4 | 1.54814 / 45.8 | element 5 |
| 11 | 125.856 | 2.34 | air |  |
| 12 | 104.138 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 28.684 | 6.98 | 1.58144 / 40.7 | element 7 |
| 14 | -153.716 | 6.34 | air |  |
| 15 | 78.51 | 3.67 | 1.497 / 81.6 | element 8 |
| 16 | -125.616 | 1.61 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -111.884 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 32.327 | 4.29 | 1.68893 / 31.1 | element 10 |
| 20 | -124.154 | 1.08 | air |  |
| 21 | -1204.327 | 1.5 | 1.85026 / 32.3 | element 11 |
| 22 | 139.318 | 0.37 | air |  |
| 23 | 56.411 | 1.77 | 1.80518 / 25.4 | element 12 |
| 24 | 67.23 | d24 | air |  |
| 25 | 35.945 | 6.2 | 1.801 / 35 | element 13 |
| 26 | -1000 | 1.5 | 1.834 / 37.2 | element 14 |
| 27 | 23.047 | 11.48 | 1.497 / 81.6 | element 15 |
| 28 | -53.099 | 0.75 | air |  |
| 29 | -3272.914 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -3272.914 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 37.277 | 7.31 | 1.48749 / 70.2 | element 17 |
| 32 | -94.39 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.447E-06 | -3.26E-10 | -1.948E-13 | -1.958E-15 |
| 29 | 0 | -3.209E-06 | 2.326E-10 | 2.241E-13 | 2.444E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.85 | mm | 0.263 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.7 | mm | 0.295 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.8 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 83.45 | mm | 0.334 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, which surfaces belong to an element.
- The thin layers (n 1.52972) at surfaces 2 and 29 are aspheric resin layers on glass, not separate
  lenses.
