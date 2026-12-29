# Zoom lens, 12 elements, 19 to 54 mm, f/3.55 to 5.97

- lens: US7599123B2/example-5
- source: US7599123B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19 to 54
- f_number: 3.55 to 5.97
- half_field_deg: 37.55 to 14.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and 2 aspheric surfaces. The focal length is 19 to 54 mm
at f/3.55 to 5.97, with a half field of 37.55 to 14.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 19 | 3.55 | 37.55 | 28.742 | 3.64 | 12.587 | 39.352422 |
| 2 | 33.91 | 3.55 | 22.95 | 9.045 | 9.501 | 6.725 | 52.098856 |
| 3 | 54 | 5.97 | 14.75 | 1.722 | 15.335 | 0.892 | 68.99028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77 | 1.7 | 1.5168 / 64.12 | element 1 |
| 2 | 17.2 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 14.913 | 9.5 | air | asphere |
| 4 | -75.005 | 1 | 1.5168 / 64.12 | element 3 |
| 5 | 40.043 | 1 | air |  |
| 6 | 41.498 | 2.9 | 1.7847 / 26.3 | element 4 |
| 7 | 154.449 | d7 | air |  |
| 8 | 35.421 | 2 | 1.5168 / 64.12 | element 5 |
| 9 | -112.618 | 0.1 | air |  |
| 10 | 29.412 | 3.5 | 1.5168 / 64.12 | element 6 |
| 11 | -30.782 | 1 | 1.71736 / 29.52 | element 7 |
| 12 | -346.892 | d12 | air |  |
| 13 | infinity | 1.8 | air | stop |
| 14 | -53.525 | 2 | 1.801 / 34.96 | element 8 |
| 15 | -11.753 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 59.45 | d16 | air |  |
| 17 | 67.189 | 0.07 | 1.55389 / 38.09 | element 10, asphere |
| 18 | 67 | 5.5 | 1.60311 / 60.68 | element 11 |
| 19 | -13.69 | 1.5 | 1.78472 / 25.68 | element 12 |
| 20 | -23.356 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.7453E-05 | 1.2299E-08 | -1.6304E-11 | 9.8357E-14 |
| 17 | 36.2019 | -2.9653E-05 | -1.3243E-07 | 1.11E-09 | -1.306E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.365 | mm | 0.157 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 33.91 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.108 | mm | 0.208 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.997 | mm | 0.276 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Field: the plots of the patent are labelled up to these angles.
