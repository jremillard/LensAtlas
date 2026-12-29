# Zoom lens, 12 elements, 11.08 to 21.17 mm, f/2.85 to 3.49

- lens: US6943958B2/example-4
- source: US6943958B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.08 to 21.17
- f_number: 2.85 to 3.49
- half_field_deg: 45.15 to 27.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens system and camera using the same". It
has 12 elements and 3 aspheric surfaces. The focal length is 11.08 to 21.17 mm at f/2.85 to 3.49,
with a half field of 45.15 to 27.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d23 | d26 |
|---|---|---|---|---|---|---|
| 1 | 11.08 | 2.85 | 45.15 | 28.71626 | 31.30349 | -0.000258 |
| 2 | 16.08 | 3.16 | 34.7 | 10.80422 | 40.12841 | -0.000307 |
| 3 | 21.17 | 3.49 | 27.75 | 1.26559 | 49.1045 | -0.000325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.0655 | 2.7 | 1.7725 / 49.6 | element 1 |
| 2 | 17.5863 | 6.612 | air |  |
| 3 | 25.7506 | 2.9 | 1.8061 / 40.92 | element 2 |
| 4 | 12.0877 | 10.3938 | air | asphere |
| 5 | 76.6337 | 1.6 | 1.8044 / 39.59 | element 3 |
| 6 | 35.3282 | 2.1363 | air |  |
| 7 | 33.4764 | 4.7115 | 1.72825 / 28.46 | element 4 |
| 8 | -185.2077 | 4.55446 | air |  |
| 9 | -89.4707 | 1.5 | 1.883 / 40.76 | element 5 |
| 10 | 75.9172 | 0.291 | air |  |
| 11 | 52.6242 | 3 | 1.76182 / 26.52 | element 6 |
| 12 | 441.0221 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 32.9566 | 3.4867 | 1.56732 / 42.82 | element 7 |
| 15 | -63.1956 | 5.5488 | air |  |
| 16 | 509.8453 | 3.9566 | 1.497 / 81.54 | element 8 |
| 17 | -18.2618 | 1.7488 | 1.804 / 46.57 | element 9 |
| 18 | 56.1153 | 0.1174 | air |  |
| 19 | 23.7029 | 8.1876 | 1.58313 / 59.38 | element 10, asphere |
| 20 | -25.8538 | 0.1076 | air | asphere |
| 21 | -53.7863 | 2.9145 | 1.8061 / 40.92 | element 11 |
| 22 | 20.0996 | 8.9527 | 1.497 / 81.54 | element 12 |
| 23 | -19.0753 | d23 | air |  |
| 24 | infinity | 4.65 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.9686 | 1.3528E-05 | -2.1707E-08 | 1.0537E-10 | -1.4357E-12 |
| 19 | -2.5267 | 1.022E-05 | 5.0542E-08 | -4.7099E-10 | 0 |
| 20 | -1.1009 | 2.8262E-05 | 2.5189E-08 | -4.7553E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.08 | mm | 0.0443 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 16.08 | mm | 0.0643 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.17 | mm | 0.0847 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
