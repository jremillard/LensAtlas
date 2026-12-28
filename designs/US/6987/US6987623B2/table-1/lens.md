# Zoom lens, 7 elements, 16.212 to 10.962 mm, f/3.57 to 3.55

- lens: US6987623B2/table-1
- source: US6987623B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.212 to 10.962
- f_number: 3.57 to 3.55
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Image size changeable fisheye lens system". It has
7 elements and one aspheric surface. The focal length is 16.212 to 10.962 mm at f/3.57 to 3.55, with
a half field of 89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 16.212 | 3.57 | 89 | 2 | 51.188665 |
| 2 | 13.121 | 3.54 | 89 | 7.011 | 43.541958 |
| 3 | 10.962 | 3.55 | 89 | 12.188 | 38.200383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71 | 1.5 | 1.804 / 46.58 | element 1 |
| 2 | 15.7944 | 11.7234 | air |  |
| 3 | 868.2237 | 1.5 | 1.804 / 46.58 | element 2 |
| 4 | 42.0729 | 26.9915 | air |  |
| 5 | 22.9118 | 6 | 1.5927 / 35.3 | element 3 |
| 6 | -33.3466 | 6.7773 | 1.7725 / 49.61 | element 4 |
| 7 | 28.7036 | 2.0288 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 26.0111 | 9.9565 | 1.497 / 81.61 | element 5 |
| 10 | -60.0591 | 8.5864 | air | asphere |
| 11 | 44.5158 | 11 | 1.497 / 81.61 | element 6 |
| 12 | -17.6786 | 1.5 | 1.84666 / 23.78 | element 7 |
| 13 | -37.3462 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.1259E-05 | 7.1821E-17 | 9.5022E-22 | 1.1088E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.212 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.189 | mm | 0.205 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 89 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.121 | mm | 0.0525 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.543 | mm | 0.174 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 89 deg, position 2 | 17.2 | mm | 0.344 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.962 | mm | 0.0438 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.2 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 89 deg, position 3 | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, Abbe numbers.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): no ray gets through at this field.
