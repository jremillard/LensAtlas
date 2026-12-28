# Zoom lens, 13 elements, 4.65 to 65.999 mm, f/3.5 to 6.13

- lens: US8379114B2/embodiment-3
- source: US8379114B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 65.999
- f_number: 3.5 to 6.13
- half_field_deg: 42.23 to 3.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 7 aspheric surfaces. The focal length is 4.65 to 65.999 mm at f/3.5 to 6.13,
with a half field of 42.23 to 3.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.50112 | 42.2347 | 0.3002 | 15.5839 | 1.8191 | 3.8107 | 3.6105 | 2.5047 | 0.883298 |
| 2 | 17.4 | 4.80548 | 12.6784 | 12.8036 | 5.5131 | 0.3 | 5.6079 | 3.2039 | 8.157 | 0.905931 |
| 3 | 65.9987 | 6.12628 | 3.3231 | 23.921 | 1 | 0.3 | 8.8918 | 7.7778 | 3.004 | 0.835018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2275 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 26.3968 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 26.3968 | 2.7676 | 1.497 / 81.6 | element 3 |
| 4 | infinity | 0.15 | air |  |
| 5 | 25.5666 | 2.1045 | 1.72916 / 54.7 | element 4 |
| 6 | 96.926 | d6 | air |  |
| 7 | 80.4229 | 0.3 | 1.85135 / 40.1 | element 5 |
| 8 | 5.0694 | 2.8625 | air | asphere |
| 9 | -20.5758 | 0.3 | 1.713 / 53.9 | element 6 |
| 10 | 19.7566 | 0.0891 | air |  |
| 11 | 10.5574 | 1.2542 | 1.94595 / 18 | element 7 |
| 12 | 38.9232 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 4.713 | 2.6102 | 1.52501 / 70.3 | element 8, asphere |
| 15 | -13.8414 | 0.3 | air | asphere |
| 16 | -289.1427 | 0.8717 | 1.713 / 53.9 | element 9 |
| 17 | -11.3879 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -11.3879 | 0.4 | 1.684 / 31.3 | element 11 |
| 19 | 13.7756 | d19 | air | asphere |
| 20 | -44.7241 | 0.5 | 1.684 / 31.3 | element 12, asphere |
| 21 | 14.393 | d21 | air |  |
| 22 | 13.0871 | 2.1806 | 1.52501 / 70.3 | element 13, asphere |
| 23 | -22.0314 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.46857E-05 | -1.42774E-05 | 1.22101E-06 | -4.56674E-08 | 0 |
| 14 | 0 | -3.01432E-04 | -3.70976E-05 | -7.5971E-08 | -6.85861E-07 | 0 |
| 15 | 0 | -1.42871E-05 | -7.78611E-05 | -5.16677E-06 | 0 | 0 |
| 19 | 0 | 2.12628E-03 | 1.85895E-04 | 7.7853E-06 | 5.25696E-07 | 0 |
| 20 | 0 | -4.22672E-04 | -1.27349E-06 | 1.98123E-06 | -8.48436E-08 | 0 |
| 22 | 0 | -4.50474E-04 | 3.922E-05 | -3.01283E-06 | 8.36976E-08 | -1.90421E-09 |
| 23 | 0 | -6.25022E-04 | 2.69503E-05 | -1.08403E-06 | -1.30107E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88368 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2347 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 17.4 | mm | 0.0696 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.90673 | mm | 0.0087 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6784 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 65.9987 | mm | 0.264 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.83685 | mm | 0.033 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.3231 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
