# Zoom lens, 7 elements, 15.995 to 10.894 mm, f/3.57 to 3.58

- lens: US6987623B2/example-2
- source: US6987623B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 15.995 to 10.894
- f_number: 3.57 to 3.58
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Image size changeable fisheye lens system". It has
7 elements and one aspheric surface. The focal length is 15.995 to 10.894 mm at f/3.57 to 3.58, with
a half field of 89 degrees. The table gives 2 positions.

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
| 1 | 15.995 | 3.57 | 89 | 2 | 50.281624 |
| 2 | 10.894 | 3.58 | 89 | 14.083 | 38.19887 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68 | 1.5 | 1.804 / 46.58 | element 1 |
| 2 | 16.5574 | 11.5166 | air |  |
| 3 | -2260.8901 | 1.5 | 1.804 / 46.58 | element 2 |
| 4 | 30.2068 | 9.0698 | air |  |
| 5 | 25.3773 | 11 | 1.5927 / 35.3 | element 3 |
| 6 | -19.4665 | 11 | 1.7432 / 49.32 | element 4 |
| 7 | 58.8171 | 11.0513 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 26.6193 | 9.4624 | 1.497 / 81.61 | element 5 |
| 10 | -31.9272 | 8.5344 | air | asphere |
| 11 | -52.2854 | 11 | 1.497 / 81.61 | element 6 |
| 12 | -14.2167 | 1.5 | 1.84666 / 23.78 | element 7 |
| 13 | -21.7709 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.2117E-05 | -1.5061E-15 | -1.84E-20 | -2.3291E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.995 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.282 | mm | 0.201 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 89 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.894 | mm | 0.0436 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.199 | mm | 0.153 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 89 deg, position 2 | 14.2 | mm | 0.284 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, Abbe numbers.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through): no ray gets
  through at this field.
