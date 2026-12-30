# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9

- lens: US7961409B2/example-2
- source: US7961409B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.9
- half_field_deg: 38.4 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for zooming". It has 12 elements and one aspheric surface. The focal length is 18.5 to 53.4 mm at
f/3.6 to 5.9, with a half field of 38.4 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 38.4 | 31.038 | 3.796 | 13.866 | 37.818827 |
| 2 | 34.8 | 4.6 | 22.1 | 9.04 | 9.136 | 8.526 | 53.647705 |
| 3 | 53.4 | 5.9 | 14.7 | 1.468 | 12.904 | 4.757 | 72.797038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.2745 | 1.8 | 1.5168 / 64.1 | element 1 |
| 2 | 15.5 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 13.2795 | 9 | air | asphere |
| 4 | -156.555 | 1.5 | 1.5168 / 64.1 | element 3 |
| 5 | 32.0305 | 0.5 | air |  |
| 6 | 25.4347 | 3 | 1.755199 / 27.51 | element 4 |
| 7 | 56.1425 | d7 | air |  |
| 8 | 28.5221 | 1 | 1.784723 / 25.68 | element 5 |
| 9 | 15.8457 | 3.2 | 1.51742 / 52.31 | element 6 |
| 10 | -92.5316 | 3.951 | air |  |
| 11 | 27.3382 | 1.8 | 1.518601 / 69.98 | element 7 |
| 12 | -1019.58 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -45.4911 | 2.5 | 1.85026 / 32.35 | element 8 |
| 15 | -11.81 | 1 | 1.794997 / 45.29 | element 9 |
| 16 | 65.4532 | d16 | air |  |
| 17 | -201.478 | 2.5 | 1.49782 / 82.52 | element 10 |
| 18 | -24.2776 | 0.1 | air |  |
| 19 | 52.9747 | 5.8 | 1.5168 / 64.1 | element 11 |
| 20 | -17.3379 | 1 | 1.80384 / 33.89 | element 12 |
| 21 | -57.0853 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4102 | -2.5862E-06 | -2.9897E-08 | 1.2079E-10 | -5.2684E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.819 | mm | 0.151 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.4 deg, position 1 | 14 | mm | 0.28 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.646 | mm | 0.215 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.796 | mm | 0.291 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
