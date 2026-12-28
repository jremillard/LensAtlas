# Zoom lens, 15 elements, 15.71 to 23.59 mm, f/2.09 to 2.34

- lens: US9086560B2/example-4
- source: US9086560B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.71 to 23.59
- f_number: 2.09 to 2.34
- half_field_deg: 39.7 to 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image projection apparatus
including the same". It has 15 elements and 2 aspheric surfaces. The focal length is 15.71 to 23.59
mm at f/2.09 to 2.34, with a half field of 39.7 to 29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d11 | d16 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.71 | 2.09 | 39.7 | 41.15 | 2.01 | 1.5 | 4.62 | 1 | 7.112659 |
| 2 | 19.44 | 2.22 | 33.9 | 20.33 | 8.23 | 5.01 | 4.7 | 12 | 7.015351 |
| 3 | 23.59 | 2.34 | 29 | 5 | 9.1 | 9.14 | 3.48 | 23.56 | 6.901043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 487.289 | 3 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 53.083 | 13.56 | air |  |
| 3 | 180.128 | 3 | 1.772499 / 49.6 | element 2, asphere |
| 4 | 28.487 | 15.67 | air |  |
| 5 | -35.121 | 1.8 | 1.496999 / 81.5 | element 3 |
| 6 | 94.929 | 5.75 | air |  |
| 7 | 176.927 | 1.9 | 1.92286 / 18.9 | element 4 |
| 8 | 86.983 | 8.6 | 1.720467 / 34.7 | element 5 |
| 9 | -49.721 | d9 | air |  |
| 10 | 86.153 | 3.3 | 1.548141 / 45.8 | element 6 |
| 11 | 681.902 | d11 | air |  |
| 12 | 78.901 | 4.1 | 1.698947 / 30.1 | element 7 |
| 13 | -325.809 | 23.95 | air |  |
| 14 | -169.695 | 4.7 | 1.51633 / 64.1 | element 8 |
| 15 | -22.591 | 4.9 | 1.882997 / 40.8 | element 9 |
| 16 | -33.429 | d16 | air |  |
| 17 | infinity | 0.6 | air | stop |
| 18 | -77.986 | 1.1 | 1.850259 / 32.3 | element 10 |
| 19 | 23.542 | 5.9 | 1.51633 / 64.1 | element 11 |
| 20 | -40.72 | d20 | air |  |
| 21 | -21.824 | 1.3 | 1.850259 / 32.3 | element 12 |
| 22 | 100.083 | 6.9 | 1.51633 / 64.1 | element 13 |
| 23 | -27.766 | 1.71 | air |  |
| 24 | 226.799 | 10.5 | 1.43875 / 94.9 | element 14 |
| 25 | -28.98 | d25 | air |  |
| 26 | 77.314 | 5.3 | 1.808095 / 22.8 | element 15 |
| 27 | -302.74 | 2.75 | air |  |
| 28 | infinity | 30.02 | 1.51633 / 64.1 |  |
| 29 | infinity | 7.82 | 1.51633 / 64.1 |  |
| 30 | infinity | 19.5 | 1.805182 / 25.4 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.46642E-06 | -5.68504E-09 | 6.27502E-12 | -4.07337E-15 | 1.54366E-18 |
| 3 | 0 | -5.42242E-06 | 5.41037E-09 | -1.21441E-12 | -6.57542E-15 | 6.9751E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.71 | mm | 0.0628 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 45.78 | mm | 0.183 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.7 deg, position 1 | 13.1 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 19.44 | mm | 0.0778 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 45.78 | mm | 0.183 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 33.9 deg, position 2 | 13.1 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.59 | mm | 0.0944 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 45.78 | mm | 0.183 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 29.0 deg, position 3 | 13.1 | mm | 0.262 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_2` (calculated 45.5226): printed BF 45.78 is constant over zoom but the
  table's paraxial focus gives 45.52.
- **Doubtful value** `bf_3` (calculated 45.4083): printed BF 45.78 is constant over zoom but the
  table's paraxial focus gives 45.41.
