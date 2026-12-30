# Zoom lens, 16 elements, 18.5 to 137.2 mm, f/3.45 to 5.89

- lens: US10670848B2/example-2
- source: US10670848B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 137.2
- f_number: 3.45 to 5.89
- half_field_deg: 39.03 to 5.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device and
method for manufacturing variable power optical system". It has 16 elements and 3 aspheric surfaces.
The focal length is 18.5 to 137.2 mm at f/3.45 to 5.89, with a half field of 39.03 to 5.75 degrees.
The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d17 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.45 | 39.03 | 1.5 | 21.129 | 5.97 | 3.062 | 2.5 | 11.23 | 38.024897 |
| 2 | 70.1 | 5.13 | 11.09 | 29.46 | 6.175 | 3.536 | 5.497 | 6.941 | 6.789 | 67.563542 |
| 3 | 137.2 | 5.89 | 5.75 | 43.956 | 3 | 2 | 7.033 | 8.73 | 5 | 74.633779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.7224 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 69.261 | 9.569 | 1.49782 / 82.51 | element 2 |
| 3 | -215.6328 | 0.1 | air |  |
| 4 | 59.9128 | 5.133 | 1.7725 / 49.61 | element 3 |
| 5 | 210.3577 | d5 | air |  |
| 6 | 151.4197 | 0.15 | 1.55389 / 38.23 | element 4, asphere |
| 7 | 141.4818 | 1.2 | 1.7725 / 49.61 | element 5 |
| 8 | 13.4456 | 5.852 | air |  |
| 9 | -46.954 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 50.1225 | 0.5 | air |  |
| 11 | 27.2349 | 5.33 | 1.84666 / 23.78 | element 7 |
| 12 | -29.7129 | 0.313 | air |  |
| 13 | -26.7614 | 1 | 1.883 / 40.76 | element 8 |
| 14 | 69.142 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 28.2763 | 4.5 | 1.49782 / 82.51 | element 9, asphere |
| 17 | -63.7625 | d17 | air |  |
| 18 | 41.6479 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 25.3852 | 6.3 | 1.48749 / 70.4 | element 11 |
| 20 | -26.7 | d20 | air |  |
| 21 | -67.5835 | 1.4 | 1.7725 / 49.61 | element 12, asphere |
| 22 | 18.4411 | 2.6 | 1.85026 / 32.35 | element 13 |
| 23 | 30.5414 | d23 | air |  |
| 24 | 126.3398 | 3.816 | 1.54282 / 48.67 | element 14 |
| 25 | -47.7988 | 0.1 | air |  |
| 26 | 42.8945 | 7.746 | 1.48749 / 70.4 | element 15 |
| 27 | -20.5949 | 1.3 | 1.90265 / 35.7 | element 16 |
| 28 | -57.7623 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.5648 | 8.42661E-06 | -5.67193E-08 | 2.35593E-10 | -4.71958E-13 |
| 16 | -1.6804 | -2.20261E-05 | 1.26254E-08 | -2.16161E-10 | 0 |
| 21 | 0.4368 | 7.94766E-06 | 4.75605E-09 | 1.24853E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.02 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.03 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70.1 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.56 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 137.2 | mm | 0.549 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.63 | mm | 0.299 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
