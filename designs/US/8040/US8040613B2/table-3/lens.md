# Zoom lens, 12 elements, 6.942 to 19.617 mm, f/3.72 to 4.7

- lens: US8040613B2/table-3
- source: US8040613B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.942 to 19.617
- f_number: 3.72 to 4.7
- half_field_deg: 31.91 to 11.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 5 aspheric surfaces. The focal length is
6.942 to 19.617 mm at f/3.72 to 4.7, with a half field of 31.91 to 11.46 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.9422 | 3.71987 | 31.9134 | 0.80028 | 6.16452 | 4.46935 | 5.74099 | 1.35704 | 0.599352 |
| 2 | 12.00076 | 3.53689 | 18.6262 | 6.50053 | 1.00014 | 3.93342 | 3.17604 | 3.92204 | 0.600338 |
| 3 | 19.61658 | 4.69559 | 11.4637 | 10.23411 | 1.00014 | 0.19991 | 1.39989 | 5.69818 | 0.599999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.4312 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 8.2354 | 1.8 | air |  |
| 3 | infinity | 7.4 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.7128 | 2.2 | 1.76802 / 49.23 | element 2, asphere |
| 6 | -23.937 | d6 | air | asphere |
| 7 | -19.176 | 0.6 | 1.755 / 52.32 | element 3 |
| 8 | 8.9392 | 0.71 | air |  |
| 9 | -80.957 | 0.6 | 1.755 / 52.32 | element 4 |
| 10 | 6.6255 | 1.35 | 2.00069 / 25.46 | element 5 |
| 11 | 27.847 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.2898 | 2.5 | 1.58313 / 59.44 | element 6, asphere |
| 14 | -11.8097 | 0.2 | air | asphere |
| 15 | 8.8076 | 2.5 | 1.568829 / 56.05 | element 7 |
| 16 | -10.7395 | 0.6 | 1.90366 / 31.31 | element 8 |
| 17 | 8.9118 | d17 | air |  |
| 18 | 10.6467 | 2.7 | 1.59201 / 67.05 | element 9, asphere |
| 19 | -7.2329 | 0.6 | 2.00069 / 25.46 | element 10 |
| 20 | -11.9754 | d20 | air |  |
| 21 | -8.0256 | 0.6 | 2.00069 / 25.46 | element 11 |
| 22 | 7.6826 | 2.3 | 1.94595 / 17.98 | element 12 |
| 23 | -20.0633 | 0.5528 | air |  |
| 24 | infinity | 0.65 | 1.54437 / 70.51 |  |
| 25 | infinity | 1.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.6201E-05 | -1.3446E-07 | 1.9503E-09 |
| 6 | 0 | -8.601E-05 | 3.5001E-07 | -4.6387E-09 |
| 13 | 0 | -2.5857E-04 | -1.6588E-05 | 3.5872E-08 |
| 14 | 0 | 1.3216E-04 | -1.5403E-05 | 0 |
| 18 | -4.5447 | 3.8033E-04 | -1.1204E-05 | 2.1159E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9422 | mm | 0.0278 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59948 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 12.00076 | mm | 0.048 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59948 | mm | 0.006 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 19.61658 | mm | 0.0785 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59948 | mm | 0.00981 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
