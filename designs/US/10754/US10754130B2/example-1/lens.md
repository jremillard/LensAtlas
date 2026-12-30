# Zoom lens, 13 elements, 1 to 32.844 mm, f/3.51 to 7.21

- lens: US10754130B2/example-1
- source: US10754130B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 32.844
- f_number: 3.51 to 7.21
- half_field_deg: 43.64 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 13 elements and 3 aspheric surfaces. The focal length is 1 to
32.844 mm at f/3.51 to 7.21, with a half field of 43.64 to 1.57 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.51252 | 43.6408 | 0.15801 | 5.98317 | 0.63102 | 2.10126 | 0.191906 |
| 2 | 5.71106 | 5.31961 | 8.71165 | 5.32566 | 1.77271 | 3.60864 | 1.3341 | 0.191941 |
| 3 | 32.84422 | 7.20866 | 1.57082 | 9.14383 | 0.38375 | 3.37272 | 3.23919 | 0.191988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.71912 | 0.21445 | 1.801 / 34.92 | element 1 |
| 2 | 7.61617 | 0.83521 | 1.497 / 81.73 | element 2 |
| 3 | -51.61073 | 0.02258 | air |  |
| 4 | 8.12988 | 0.58691 | 1.603 / 65.44 | element 3 |
| 5 | 136.27818 | d5 | air |  |
| 6 | 29.81441 | 0.11287 | 1.788 / 47.35 | element 4 |
| 7 | 1.46108 | 0.79007 | air |  |
| 8 | -3.21279 | 0.12415 | 1.903658 / 31.31 | element 5 |
| 9 | 14.58795 | 0.02257 | air |  |
| 10 | 3.53665 | 0.58691 | 1.92286 / 20.88 | element 6 |
| 11 | -3.53643 | 0.07111 | air |  |
| 12 | -2.52745 | 0.12415 | 1.8044 / 39.61 | element 7 |
| 13 | 129.75512 | d13 | air |  |
| 14 | infinity | 0.15801 | air | stop |
| 15 | 1.65103 | 0.49661 | 1.497103 / 81.56 | element 8, asphere |
| 16 | -5.88131 | 0.02257 | air | asphere |
| 17 | 1.75951 | 0.49661 | 1.53172 / 48.78 | element 9 |
| 18 | -1316.98524 | 0.09029 | 1.910822 / 35.25 | element 10 |
| 19 | 1.36799 | 0.14673 | air |  |
| 20 | 3.69061 | 0.38375 | 1.497 / 81.73 | element 11 |
| 21 | -3.69039 | d21 | air |  |
| 22 | 3.21095 | 0.13544 | 1.497 / 81.73 | element 12 |
| 23 | 1.4624 | d23 | air |  |
| 24 | 3.02088 | 0.49661 | 1.5311 / 55.9 | element 13, asphere |
| 25 | -10.85897 | 0.13544 | air |  |
| 26 | infinity | 0.16027 | 1.5168 / 63.88 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -0.6215 | 2.81952E-04 | 0 |
| 16 | 0 | 1.71338E-02 | -3.18963E-03 |
| 24 | 4.0998 | 8.89882E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.19187 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.71106 | mm | 0.0228 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.19188 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 32.84422 | mm | 0.131 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.19189 | mm | 0.0164 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
