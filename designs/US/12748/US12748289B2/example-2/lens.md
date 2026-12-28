# Zoom lens, 12 elements, 36.066 to 67.931 mm, f/4.84 to 5.77

- lens: US12748289B2/example-2
- source: US12748289B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.066 to 67.931
- f_number: 4.84 to 5.77
- half_field_deg: 39.6 to 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 2 aspheric surfaces. The focal length is 36.066 to 67.931 mm at f/4.84 to 5.77, with a
half field of 39.6 to 21.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.066 | 4.84 | 39.6 | 22.619 | 2.062 | 4.882 |
| 2 | 49.461 | 5.3 | 29.4 | 10.563 | 3.337 | 13.563 |
| 3 | 67.931 | 5.77 | 21.8 | 1.47 | 4.883 | 24.954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.01322 | 1.85 | 1.74 / 28.3 | element 1 |
| 2 | 24.32746 | 3.829 | air |  |
| 3 | 54.22078 | 1.5 | 1.58313 / 59.37 | element 2 |
| 4 | 20.93596 | 5.878 | air |  |
| 5 | -371.47191 | 1.01 | 1.51742 / 52.43 | element 3 |
| 6 | 21.26359 | 5.68 | 1.91082 / 35.25 | element 4 |
| 7 | 201.03756 | 3.078 | air |  |
| 8 | -59.57656 | 1.029 | 1.48749 / 70.44 | element 5 |
| 9 | -193.21632 | d9 | air |  |
| 10 | infinity | 1.292 | air | stop |
| 11 | 18.56917 | 4.933 | 1.497 / 81.61 | element 6 |
| 12 | -41.16804 | 2.621 | air |  |
| 13 | -20.63867 | 1 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -35.83396 | 3.952 | air | asphere |
| 15 | 325.50755 | 1 | 1.744 / 44.79 | element 8 |
| 16 | 19.85611 | 5.434 | 1.497 / 81.61 | element 9 |
| 17 | -19.33201 | d17 | air |  |
| 18 | 118.65126 | 1 | 1.48749 / 70.44 | element 10 |
| 19 | 29.73613 | 14.109 | air |  |
| 20 | -20.52482 | 1.5 | 1.74 / 28.3 | element 11 |
| 21 | -39.7167 | d21 | air |  |
| 22 | 208.75166 | 5.125 | 1.84666 / 23.78 | element 12 |
| 23 | -135.57356 | 18.777 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.129 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0 | 1.2894697E-04 | -1.9157405E-06 | -5.4548703E-07 | 9.9605706E-08 | -1.5444211E-08 | 1.0067884E-09 | -2.585455E-11 |
| 14 | 0 | 1.6815912E-04 | -3.987921E-06 | 3.8433489E-07 | -9.0228037E-08 | 8.5412426E-09 | -5.0227346E-10 | 7.2931536E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.066 | mm | 0.144 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.785 | mm | 0.0871 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 49.461 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.785 | mm | 0.0871 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 67.931 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.785 | mm | 0.0871 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
