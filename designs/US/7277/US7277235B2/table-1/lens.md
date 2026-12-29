# Zoom lens, 16 elements, 18.5 to 130.94 mm, f/3.8 to 5.9

- lens: US7277235B2/table-1
- source: US7277235B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 130.94
- f_number: 3.8 to 5.9
- half_field_deg: 38.9 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 18.5 to 130.94 mm at f/3.8 to 5.9, with a half field of 38.9
to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.8 | 38.9 | 2.61 | 24.56 | 8.01 | 38.09841 |
| 2 | 69.99 | 3.8 | not given | 32.84 | 7.36 | 2.48 | 63.056026 |
| 3 | 130.94 | 5.9 | 6.05 | 43.56 | 1.5 | 1.1 | 73.107991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.5788 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 62.9349 | 8 | 1.62041 / 60.29 | element 2 |
| 3 | -959.3109 | 0.1 | air |  |
| 4 | 52.1972 | 5.3104 | 1.63854 / 55.38 | element 3 |
| 5 | 154.0444 | d5 | air |  |
| 6 | 512.7257 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 253.6448 | 1 | 1.8061 / 40.94 | element 5 |
| 8 | 14.3723 | 5.5584 | air |  |
| 9 | -31.2202 | 1 | 1.804 / 46.58 | element 6 |
| 10 | 35.7077 | 0.2 | air |  |
| 11 | 29.2887 | 4.8 | 1.84666 / 23.78 | element 7 |
| 12 | -23.7594 | 0.35 | air |  |
| 13 | -20.8706 | 1 | 1.834 / 37.17 | element 8 |
| 14 | -99.6658 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 32.8767 | 2.8 | 1.497 / 81.61 | element 9 |
| 17 | -122.8806 | 0.1 | air |  |
| 18 | 37.4982 | 2.8002 | 1.48749 / 70.24 | element 10 |
| 19 | 976.1324 | 8.445 | air |  |
| 20 | -26.4571 | 1 | 1.84666 / 23.78 | element 11 |
| 21 | -75.5039 | d21 | air |  |
| 22 | 35.9134 | 5.167 | 1.51633 / 64.14 | element 12 |
| 23 | -42.6826 | 0.5998 | air |  |
| 24 | -394.9746 | 4.5688 | 1.51823 / 58.96 | element 13 |
| 25 | -23.1325 | 0.8638 | air |  |
| 26 | -21.8212 | 1 | 1.804 / 46.58 | element 14 |
| 27 | -301.1549 | 0.05 | 1.55389 / 38.09 | element 15 |
| 28 | -101.3732 | 1 | air | asphere |
| 29 | -76.2405 | 3.2 | 1.48749 / 70.24 | element 16 |
| 30 | -26.5516 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1 | 1.3478E-05 | -4.1953E-08 | 2.5392E-10 | -1.1821E-12 | 2.5331E-15 |
| 28 | -1 | 2.7098E-05 | -2.6979E-09 | 4.4079E-10 | -5.1507E-12 | 1.7994E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1 | mm | 0.152 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 69.99 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.94 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.34 | mm | 0.289 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `bf_2` (calculated 63.056): printed Bf 61.00 disagrees with the printed
  spacings (paraxial 63.06).
- **Doubtful value** `bf_3` (calculated 73.108): printed Bf 72.34 disagrees with the printed
  spacings (paraxial 73.11).
- Field: the plots of the patent are labelled up to this height.
