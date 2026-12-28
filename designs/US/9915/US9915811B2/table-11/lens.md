# Zoom lens, 17 elements, 28.7 to 44.66 mm, f/4.6

- lens: US9915811B2/table-11
- source: US9915811B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 44.66
- f_number: 4.6
- half_field_deg: 45.3 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system having first, second,
and fourth lens groups which move during zooming". It has 17 elements and 2 aspheric surfaces. The
focal length is 28.7 to 44.66 mm at f/4.6, with a half field of 45.3 to 31.8 degrees. The table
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
| 1 | 28.7 | 4.6 | 45.3 | 25.639 | 4.92 | 20.866 | 66.129494 |
| 2 | 35 | 4.6 | 38.8 | 15.262 | 10.014 | 14.202 | 73.782171 |
| 3 | 44.66 | 4.6 | 31.8 | 5.791 | 16.224 | 5.816 | 86.001681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.846 | 2.16 | 1.8061 / 40.9 | element 1 |
| 2 | 27.341 | 0.2 | 1.52972 / 42.7 |  |
| 3 | 23.079 | 7.84 | air | asphere |
| 4 | 52.16 | 1.65 | 1.741 / 52.7 | element 2 |
| 5 | 29.806 | 10.81 | air |  |
| 6 | -77.937 | 1.9 | 1.64 / 60.1 | element 3 |
| 7 | 48.71 | 5.65 | air |  |
| 8 | 55.331 | 9.12 | 1.59551 / 39.2 | element 4 |
| 9 | -109.115 | d9 | air |  |
| 10 | 51.629 | 4.77 | 1.53172 / 48.9 | element 5 |
| 11 | 182.79 | 2.15 | air |  |
| 12 | 101.662 | 1.5 | 1.8 / 29.9 | element 6 |
| 13 | 27.218 | 7.34 | 1.58144 / 40.7 | element 7 |
| 14 | -137.754 | 6.226 | air |  |
| 15 | 86.979 | 3.44 | 1.497 / 81.6 | element 8 |
| 16 | -148.336 | 1.74 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | -96.136 | 1.5 | 1.83481 / 42.7 | element 9 |
| 19 | 36.406 | 3.98 | 1.69895 / 30.1 | element 10 |
| 20 | -128.522 | 1.08 | air |  |
| 21 | 4320.238 | 1.5 | 1.834 / 37.2 | element 11 |
| 22 | 114.364 | 0.58 | air |  |
| 23 | 63.061 | 1.77 | 1.79504 / 28.7 | element 12 |
| 24 | 81.995 | d24 | air |  |
| 25 | 42.173 | 5 | 1.8044 / 39.6 | element 13 |
| 26 | -1000 | 1.5 | 1.8061 / 40.9 | element 14 |
| 27 | 26.07 | 10.84 | 1.497 / 81.6 | element 15 |
| 28 | -54.507 | 0.75 | air |  |
| 29 | -1623.804 | 0.2 | 1.52972 / 42.7 | asphere |
| 30 | -1623.804 | 1.5 | 1.834 / 37.2 | element 16 |
| 31 | 37.653 | 7.43 | 1.497 / 81.6 | element 17 |
| 32 | -83.132 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.674E-06 | -4.322E-10 | 7.364E-13 | -2.496E-15 |
| 29 | 0 | -2.701E-06 | 5.859E-10 | -4.42E-13 | 1.221E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 66.13 | mm | 0.265 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.3 deg, position 1 | 27.8 | mm | 0.556 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.78 | mm | 0.295 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 38.8 deg, position 2 | 27.8 | mm | 0.556 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 44.66 | mm | 0.179 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86 | mm | 0.344 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 31.8 deg, position 3 | 27.8 | mm | 0.556 | printed | TABLE-US-00011 or the text next to it |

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
