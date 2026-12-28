# Zoom lens, 6 elements, 5.2 to 19.387 mm, f/3.16 to 6.83

- lens: US8885265B2/embodiment-3
- source: US8885265B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 19.387
- f_number: 3.16 to 6.83
- half_field_deg: 37.39 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 5.2 to 19.387 mm at f/3.16 to 6.83,
with a half field of 37.39 to 11.4 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.162 | 37.3921 | 11.4974 | 3.6804 | 3.1825 | 0.428193 |
| 2 | 10.0667 | 4.50406 | 21.4317 | 4.6086 | 9.0366 | 2.3788 | 0.423282 |
| 3 | 19.3865 | 6.82842 | 11.3976 | 0.5 | 17.173 | 2.8899 | 0.45048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2000 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 5.1521 | 1.3422 | air |  |
| 3 | 8.0445 | 1.5038 | 1.6069 / 27 | element 2, asphere |
| 4 | 21.9664 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.9162 | 2.3191 | 1.883 / 40.8 | element 3 |
| 7 | -6.9157 | 0.5391 | 1.78472 / 25.7 | element 4 |
| 8 | 6.1514 | 0.3 | air |  |
| 9 | 3.8224 | 0.8 | 1.5431 / 56 | element 5, asphere |
| 10 | 3.9588 | d10 | air | asphere |
| 11 | 488.6311 | 1.5755 | 1.5431 / 56 | element 6, asphere |
| 12 | -10.5296 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.48496E-05 | -1.14574E-05 | -1.84821E-06 | 5.19667E-07 | -6.35477E-08 | 3.64172E-09 | -7.48738E-11 |
| 4 | 0 | -3.21723E-04 | -4.01299E-05 | 2.07787E-06 | -1.73797E-07 | 6.49639E-09 | 0 | 0 |
| 9 | 0 | 1.0614E-04 | 3.4661E-04 | -4.41339E-04 | 7.12444E-05 | -6.0983E-06 | 0 | 0 |
| 10 | 0 | 6.7007E-03 | 4.67279E-04 | -2.98067E-04 | 1.26587E-05 | 0 | 0 | 0 |
| 11 | 0 | 6.71872E-06 | -3.79147E-05 | 8.40899E-06 | -2.86815E-07 | 2.78882E-09 | 0 | 0 |
| 12 | 0 | 4.44173E-04 | -6.87996E-05 | 7.72775E-06 | -7.73645E-08 | -3.45164E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42818 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3921 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 10.0667 | mm | 0.0403 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.42324 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 19.3865 | mm | 0.0775 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45041 | mm | 0.00969 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
