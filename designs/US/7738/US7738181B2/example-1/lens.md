# Zoom lens, 11 elements, 6.5 to 61 mm, f/3.8 to 3.7

- lens: US7738181B2/example-1
- source: US7738181B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 61
- f_number: 3.8 to 3.7
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens and optical apparatus having zoom lens".
It has 11 elements and 4 aspheric surfaces. The focal length is 6.5 to 61 mm at f/3.8 to 3.7, with a
half field of 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.8 | 4.096 | 0.9 | 15.40831 | 5.02154 | 6.51775 | 4.209442 |
| 2 | 30 | 4.1 | not given | 10.93565 | 5.37266 | 1.42306 | 10.11623 | 4.209344 |
| 3 | 61 | 3.7 | not given | 13.96348 | 2.34483 | 8.06457 | 3.47472 | 4.209325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9603 | 1.4 | 1.94595 / 17.98 | element 1 |
| 2 | 21.0289 | 6.1 | 1.49782 / 82.56 | element 2 |
| 3 | 327.6951 | 0.1 | air |  |
| 4 | 17.2279 | 4.7 | 1.49782 / 82.56 | element 3, asphere |
| 5 | 129.9432 | d5 | air |  |
| 6 | -2681.7744 | 1 | 1.85049 / 40.19 | element 4 |
| 7 | 4.9916 | 2.2 | air | asphere |
| 8 | -38.8019 | 1 | 1.883 / 40.77 | element 5 |
| 9 | 11.1696 | 0.9 | air |  |
| 10 | 11.6255 | 1.6 | 1.94595 / 17.98 | element 6 |
| 11 | 92.2561 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 5.3318 | 2.1 | 1.51633 / 64.06 | element 7, asphere |
| 14 | 41.82 | 0.1 | air |  |
| 15 | 12.6924 | 1 | 1.83481 / 42.72 | element 8 |
| 16 | 5.7137 | 0.8 | air |  |
| 17 | -114.0651 | 2 | 1.456 / 91.2 | element 9 |
| 18 | -12.1743 | 0 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 9.288 | 1 | 2.00069 / 25.46 | element 10 |
| 21 | 6.4169 | 3.5 | 1.456 / 91.2 | element 11 |
| 22 | -19.3341 | d22 | air | asphere |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.5192 | 5.42353E-06 | 3.74245E-09 | 0 |
| 7 | -0.7463 | 3.70121E-04 | 8.82513E-06 | 6.13778E-10 |
| 13 | -0.8679 | 1.00826E-04 | 1.60307E-05 | -9.8908E-07 |
| 22 | 0 | -8.66901E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.20934 | mm | 0.0168 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.20934 | mm | 0.0168 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 61 | mm | 0.244 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.20934 | mm | 0.0305 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
