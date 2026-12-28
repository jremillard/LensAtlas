# Zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6

- lens: US9915811B2/table-35
- source: US9915811B2
- example: Table 35, TABLE-US-00035 in text.md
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
| 1 | 28.7 | 4.6 | 45.3 | 24.943 | 4.76 | 23.709 | 66.851679 |
| 2 | 35 | 4.6 | 38.9 | 15.416 | 9.8 | 15.706 | 74.85367 |
| 3 | 43.87 | 4.6 | 32.3 | 7.739 | 17.09 | 5.82 | 84.74031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.355 | 2.5 | 1.816 / 46.6 | element 1 |
| 2 | 27.2 | 0.28 | 1.52972 / 42.7 |  |
| 3 | 23.051 | 8.47 | air | asphere |
| 4 | 62.399 | 1.65 | 1.6779 / 55.3 | element 2 |
| 5 | 31.542 | 9.36 | air |  |
| 6 | -84.472 | 2 | 1.618 / 63.4 | element 3 |
| 7 | 45.529 | 5.19 | air |  |
| 8 | 52.133 | 9.02 | 1.56732 / 42.8 | element 4 |
| 9 | -114.25 | d9 | air |  |
| 10 | 60.175 | 3.41 | 1.72047 / 34.7 | element 5 |
| 11 | 117.772 | 2.27 | air |  |
| 12 | 93.013 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 29.802 | 6.54 | 1.54814 / 45.8 | element 7 |
| 14 | -171.675 | 6.333 | air |  |
| 15 | 70.653 | 3.89 | 1.48749 / 70.2 | element 8 |
| 16 | -113.044 | 1.55 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -135.18 | 1.5 | 1.834 / 37.2 | element 9 |
| 19 | 30.999 | 4.43 | 1.69895 / 30.1 | element 10 |
| 20 | -111.532 | 1.35 | air |  |
| 21 | -161.16 | 1.5 | 1.834 / 37.2 | element 11 |
| 22 | 105.416 | 0.85 | air |  |
| 23 | 81.455 | 2.05 | 1.80518 / 25.4 | element 12 |
| 24 | 225.817 | d24 | air |  |
| 25 | 34.9 | 5.59 | 1.6968 / 55.5 | element 13 |
| 26 | -3000 | 1.5 | 1.755 / 52.3 | element 14 |
| 27 | 21.95 | 11.98 | 1.497 / 81.6 | element 15 |
| 28 | -52.568 | 0.75 | air |  |
| 29 | -4804.554 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -4804.554 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 36.559 | 7.27 | 1.48749 / 70.2 | element 17 |
| 32 | -105.169 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.577E-06 | -4.243E-10 | 7.278E-13 | -2.727E-15 |
| 29 | 0 | -3.493E-06 | 1.287E-09 | -4.405E-12 | 4.233E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00035 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.85 | mm | 0.267 | printed | TABLE-US-00035 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00035 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 74.86 | mm | 0.299 | printed | TABLE-US-00035 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.9 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 43.87 | mm | 0.175 | printed | TABLE-US-00035 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.74 | mm | 0.339 | printed | TABLE-US-00035 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 32.3 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00035 or the text next to it |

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
