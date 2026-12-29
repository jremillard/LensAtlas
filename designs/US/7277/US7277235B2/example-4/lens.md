# Zoom lens, 16 elements, 18.54 to 131 mm, f/3.8 to 5.9

- lens: US7277235B2/example-4
- source: US7277235B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 131
- f_number: 3.8 to 5.9
- half_field_deg: 38.85 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 18.54 to 131 mm at f/3.8 to 5.9, with a half field of 38.85
to 6.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 3.8 | 38.85 | 2.51 | 17.64 | 14.4674 | 38.003004 |
| 2 | 70 | 3.8 | not given | 32.84 | 6.8 | 4.3874 | 61.005043 |
| 3 | 131 | 5.9 | 6.1 | 43.08 | 2.9 | 1.1474 | 72.348373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.9952 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 69.9752 | 8.2235 | 1.618 / 63.38 | element 2 |
| 3 | -460.9193 | 0.1 | air |  |
| 4 | 50.4345 | 5.5939 | 1.6968 / 55.52 | element 3 |
| 5 | 123.3902 | d5 | air |  |
| 6 | 146.296 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 127.5372 | 1 | 1.804 / 46.58 | element 5 |
| 8 | 14.2844 | 5.4973 | air |  |
| 9 | -36.3574 | 0.9 | 1.7725 / 49.61 | element 6 |
| 10 | 77.5767 | 0.1 | air |  |
| 11 | 29.5571 | 4.3194 | 1.84666 / 23.78 | element 7 |
| 12 | -28.7383 | 0.4258 | air |  |
| 13 | -22.9928 | 0.9 | 1.8061 / 40.94 | element 8 |
| 14 | 85.0453 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 29.9631 | 1 | 1.7725 / 49.61 | element 9 |
| 17 | 19.5204 | 2.8 | 1.51633 / 64.14 | element 10 |
| 18 | -59.0056 | 0.6843 | air |  |
| 19 | -23.2552 | 0.9 | 1.7725 / 49.61 | element 11 |
| 20 | -37.5814 | d20 | air |  |
| 21 | 29.8651 | 3.909 | 1.48749 / 70.24 | element 12 |
| 22 | -83.2754 | 2.742 | air |  |
| 23 | 38.523 | 6 | 1.497 / 81.61 | element 13 |
| 24 | -5133.443 | 5.7732 | 1.84666 / 23.78 | element 14 |
| 25 | 44.4688 | 1.7212 | air |  |
| 26 | 64.6715 | 0.1 | 1.55389 / 38.09 | element 15, asphere |
| 27 | 69.8192 | 5.2636 | 1.48749 / 70.24 | element 16 |
| 28 | -54.9618 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 1.0739E-05 | 6.2727E-09 | -1.235E-10 | 4.9983E-13 |
| 26 | -1 | -2.7766E-05 | -2.0049E-08 | -1.5429E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.7 | mm | 0.259 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.5 | mm | 0.31 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `bf_2` (calculated 61.005): table 4 repeats Example 3's Bf 64.70; paraxial
  focus is 61.01.
- **Doubtful value** `bf_3` (calculated 72.3484): table 4 repeats Example 3's Bf 77.50; paraxial
  focus is 72.35.
- Field: the plots of the patent are labelled up to this height.
