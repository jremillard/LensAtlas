# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88

- lens: US11002948B2/example-6
- source: US11002948B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.89 to 2.88
- half_field_deg: 50 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 7 aspheric surfaces. The focal length is 1 to
2.61 mm at f/1.89 to 2.88, with a half field of 50 to 23.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d8 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.89 | 50 | 3.2761 | 0.6377 | 0.2899 | 0.9276 |
| 2 | 1.58 | 2.33 | 37.4 | 1.6824 | 0.2609 | 0.6096 | 1.2823 |
| 3 | 2.61 | 2.88 | 23.6 | 0.2754 | 0.2609 | 1.1989 | 1.736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.6433 | 0.2029 | 1.6935 / 53.2 | element 1 |
| 2 | 1.3035 | 1.2899 | air | asphere |
| 3 | -3.9937 | 0.1304 | 1.603 / 65.44 | element 2 |
| 4 | 4.3093 | 0.2899 | 1.7433 / 49.32 | element 3 |
| 5 | 12.5586 | 0.029 | air | asphere |
| 6 | 3.7196 | 0.2899 | 2.000694 / 25.46 | element 4 |
| 7 | 8.312 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 1.9251 | 0.5507 | 1.7433 / 49.32 | element 5, asphere |
| 10 | -6.1015 | 0.0378 | air | asphere |
| 11 | 4.285 | 0.3768 | 1.497 / 81.73 | element 6 |
| 12 | -5.571 | 0.1014 | 1.737999 / 32.26 | element 7 |
| 13 | 1.6533 | 0.3601 | air |  |
| 14 | 2.9944 | 0.1014 | 1.737999 / 32.26 | element 8 |
| 15 | 1.8979 | 0.5072 | 1.497103 / 81.56 | element 9 |
| 16 | -2.2522 | 0 | air | asphere |
| 17 | infinity | d17 | air |  |
| 18 | 2.7913 | 0.1739 | 1.6935 / 53.2 | element 10, asphere |
| 19 | 1.3004 | d19 | air | asphere |
| 20 | 3.0321 | 0.6812 | 1.72916 / 54.61 | element 11 |
| 21 | -16.5003 | 0.2958 | air |  |
| 22 | infinity | 0.0681 | 1.5168 / 63.88 |  |
| 23 | infinity | 0.1178 | air |  |
| 24 | infinity | 0.1014 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.1855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9806 | 2.33722E-02 | 3.81451E-03 | -6.76763E-05 | 4.48974E-04 |
| 5 | 0 | 7.24689E-03 | 4.57198E-04 | 7.90953E-05 | 0 |
| 9 | 0 | -9.98395E-03 | 3.95148E-04 | -9.50475E-06 | 0 |
| 10 | 0 | 2.49002E-02 | -2.57958E-03 | 5.60638E-04 | 0 |
| 16 | 0 | 9.97605E-03 | 1.11669E-02 | 0 | 0 |
| 18 | 0 | -2.41407E-01 | 2.43184E-01 | -1.21077E-01 | 0 |
| 19 | 0 | -2.90349E-01 | 2.52226E-01 | -1.44635E-01 | -2.38312E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 0.76864 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.0 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 0.76864 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 0.76864 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
