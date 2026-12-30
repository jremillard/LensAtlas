# Zoom lens, 10 elements, 4.4 to 17.65 mm, f/1.87 to 2.72

- lens: US9329371B2/example-6
- source: US9329371B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.4 to 17.65
- f_number: 1.87 to 2.72
- half_field_deg: 44.6 to 12.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 4.4 to
17.65 mm at f/1.87 to 2.72, with a half field of 44.6 to 12.79 degrees. The table gives 4 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 1.87351 | 44.5975 | 0.50284 | 18.04769 | 3.76806 | 2.6864 | 0.59985 |
| 2 | 6.5 | 2.05356 | 33.2871 | 3.52919 | 11.16843 | 4.21112 | 4.02867 | 0.599817 |
| 3 | 10.5 | 2.34281 | 21.094 | 8.27342 | 5.73233 | 5.45801 | 5.71517 | 0.599727 |
| 4 | 17.65 | 2.72209 | 12.7863 | 14.70383 | 2.28794 | 8.27788 | 6.84991 | 0.599604 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.2956 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 22.6544 | 3.7 | 1.882997 / 40.76 | element 2 |
| 3 | 190.7999 | d3 | air |  |
| 4 | 67.6303 | 0.8 | 1.8061 / 40.71 | element 3 |
| 5 | 6.3565 | 4.7 | air | asphere |
| 6 | -13.5784 | 0.5 | 1.729157 / 54.68 | element 4 |
| 7 | 228.2242 | 0.4 | air |  |
| 8 | 27.0911 | 1.9 | 1.94595 / 17.98 | element 5 |
| 9 | -95.0914 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 8.4701 | 2.6 | 1.59201 / 67.05 | element 6, asphere |
| 12 | -25.7686 | 0.2 | air | asphere |
| 13 | 8.2954 | 2.6 | 1.754999 / 52.32 | element 7 |
| 14 | -20.1046 | 0.5 | 1.90366 / 31.31 | element 8 |
| 15 | 5.5755 | 1.5 | air |  |
| 16 | -1000 | 1.4 | 1.49782 / 82.56 | element 9 |
| 17 | -12.9328 | d17 | air |  |
| 18 | 12.1411 | 1.7 | 1.59201 / 67.05 | element 10, asphere |
| 19 | 40.9199 | d19 | air |  |
| 20 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.6035E-05 | -2.5424E-06 | 9.1134E-08 | -3.7708E-09 |
| 11 | 0 | -1.3533E-04 | 5.1224E-07 | 0 | 0 |
| 12 | 0 | 1.8334E-04 | 7.9991E-07 | 0 | 0 |
| 18 | 0 | -2.7437E-05 | 1.6751E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59998 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.5975 deg, position 1 | 3.65 | mm | 0.073 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 6.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59999 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 10.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59998 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 17.65 | mm | 0.0706 | printed | lens table of Example 6 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.59999 | mm | 0.00882 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
