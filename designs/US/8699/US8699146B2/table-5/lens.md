# Zoom lens, 9 elements, 5.1 to 49.46 mm, f/3.2 to 6.1

- lens: US8699146B2/table-5
- source: US8699146B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 49.46
- f_number: 3.2 to 6.1
- half_field_deg: 39.5 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 9 aspheric
surfaces. The focal length is 5.1 to 49.46 mm at f/3.2 to 6.1, with a half field of 39.5 to 4.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d15 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.2 | 39.5 | 0.587 | 12.616 | 3.66 | 4.155 | 0.593293 |
| 2 | 16 | 4.8 | 13.8 | 11.499 | 5.501 | 12.331 | 3.378 | 0.595803 |
| 3 | 49.46 | 6.1 | 4.5 | 22.268 | 1 | 18.801 | 1.98 | 0.598193 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.065 | 0.9 | 1.94594 / 18 | element 1 |
| 2 | 15.98 | 0.54 | air |  |
| 3 | 18.805 | 2.936 | 1.59282 / 68.6 | element 2 |
| 4 | -301.798 | d4 | air |  |
| 5 | 339.395 | 0.6 | 1.83481 / 42.7 | element 3 |
| 6 | 6.038 | 2.03 | air |  |
| 7 | 178.633 | 0.6 | 1.618 / 63.4 | element 4 |
| 8 | 6.667 | 0.1 | air |  |
| 9 | 5.852 | 1.85 | 1.6355 / 23.6 | element 5, asphere |
| 10 | 24.116 | d10 | air | asphere |
| 11 | infinity | 0.6 | air | stop |
| 12 | 4.77 | 1.95 | 1.55332 / 71.7 | element 6, asphere |
| 13 | -12.33 | 0.1 | air | asphere |
| 14 | 13.982 | 1.382 | 1.60641 / 27.2 | element 7, asphere |
| 15 | 4.47 | d15 | air | asphere |
| 16 | 22.022 | 2.39 | 1.54358 / 55.7 | element 8, asphere |
| 17 | -10.105 | 0.07 | air | asphere |
| 18 | -9.48 | 0.8 | 1.60641 / 27.2 | element 9, asphere |
| 19 | -23.628 | d19 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.51 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.79E-04 | -3.36E-05 | 1.414E-06 | -1.056E-07 |
| 10 | 0 | -3.184E-04 | 7.217E-06 | -1.672E-06 | 0 |
| 12 | -1 | -1.778E-04 | 3.709E-05 | -2.459E-05 | 0 |
| 13 | 0 | 5.357E-05 | -3.179E-04 | 1.543E-05 | 0 |
| 14 | 0 | 1.021E-03 | -5.334E-04 | 6.297E-05 | 0 |
| 15 | 0 | 2.562E-03 | -2.612E-04 | 6.06E-05 | 0 |
| 16 | 0 | 3.629E-04 | -5.455E-05 | 2.399E-06 | -5.113E-08 |
| 17 | 0 | 6.367E-04 | -9.717E-05 | 4.576E-06 | -7.296E-08 |
| 18 | 0 | 1.304E-04 | -1.043E-05 | 7.565E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.5 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.008 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.8 deg, position 2 | 3.98 | mm | 0.0796 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 49.46 | mm | 0.198 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.5 deg, position 3 | 3.98 | mm | 0.0796 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
