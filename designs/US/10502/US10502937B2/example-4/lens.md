# Zoom lens, 14 elements, 3.879 to 54.9 mm, f/1.63 to 3.9

- lens: US10502937B2/example-4
- source: US10502937B2
- example: Example 4, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.879 to 54.9
- f_number: 1.63 to 3.9
- half_field_deg: 45.9 to 3.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 14 elements and 8 aspheric surfaces. The focal length is
3.879 to 54.9 mm at f/1.63 to 3.9, with a half field of 45.9 to 3.85 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.879 | 1.629 | 45.9 | 0.6 | 41.479 | 14.64 | 1.9 | 9.993 | 3.50972 |
| 2 | 14.587 | 2.899 | 13.95 | 23.23 | 18.849 | 2.035 | 8.491 | 16.007 | 3.51043 |
| 3 | 54.9 | 3.904 | 3.85 | 40.809 | 1.27 | 1.2 | 19.033 | 6.3 | 3.508809 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.71 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 37.117 | 7.55 | 1.6968 / 55.53 | element 2 |
| 3 | 201.575 | 0.25 | air |  |
| 4 | 40.159 | 4.858 | 1.72916 / 54.68 | element 3 |
| 5 | 132.825 | d5 | air |  |
| 6 | 148.223 | 0.95 | 1.7725 / 49.6 | element 4 |
| 7 | 9.956 | 6.392 | air |  |
| 8 | -25.165 | 0.8 | 1.8061 / 40.92 | element 5, asphere |
| 9 | 18.527 | 4.337 | air | asphere |
| 10 | 64.054 | 3.4 | 1.92119 / 23.96 | element 6 |
| 11 | -46.576 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 24.473 | 4.017 | 1.8061 / 40.92 | element 7, asphere |
| 14 | -62.292 | 3.643 | air | asphere |
| 15 | 24.045 | 3.2 | 1.497 / 81.54 | element 8 |
| 16 | -556.986 | 1 | 1.92119 / 23.96 | element 9 |
| 17 | 15.005 | 1.095 | air |  |
| 18 | 22.945 | 3.9 | 1.59282 / 68.63 | element 10 |
| 19 | -27.96 | d19 | air |  |
| 20 | -25.861 | 0.5 | 1.61881 / 63.85 | element 11, asphere |
| 21 | 18.383 | d21 | air | asphere |
| 22 | 18.201 | 4.6 | 1.61881 / 63.85 | element 12, asphere |
| 23 | -32.61 | 2.568 | air | asphere |
| 24 | 16.399 | 1 | 2.00069 / 25.46 | element 13 |
| 25 | 8.7 | 5 | 1.618 / 63.4 | element 14 |
| 26 | -43.134 | 1.128 | air |  |
| 27 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 1.6593E-04 | -2.501E-06 | 1.2225E-08 |
| 9 | 0 | 4.956E-05 | -2.6403E-06 | 1.4805E-08 |
| 13 | 0 | -7.5125E-06 | 5.6081E-10 | -2.6193E-10 |
| 14 | 0 | 1.4926E-05 | -4.4055E-08 | 0 |
| 20 | 0 | -6.3082E-05 | 1.0321E-06 | 0 |
| 21 | 0 | -1.0288E-04 | 5.8458E-07 | 0 |
| 22 | 0 | 1.7962E-05 | -1.7638E-07 | -3.2203E-09 |
| 23 | 0 | 1.0249E-04 | -3.9344E-07 | -2.9394E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.879 | mm | 0.0155 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.836 | mm | 0.0193 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.9 deg, position 1 | 3.75 | mm | 0.075 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 14.587 | mm | 0.0583 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.836 | mm | 0.0193 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 54.9 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.836 | mm | 0.0274 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
