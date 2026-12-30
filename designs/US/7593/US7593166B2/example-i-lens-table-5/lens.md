# Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.88 to 5.8

- lens: US7593166B2/example-i-lens-table-5
- source: US7593166B2
- example: Example I-5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 16.624
- f_number: 2.88 to 5.8
- half_field_deg: 38.19 to 12.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.75 to 16.624 mm at f/2.88 to 5.8,
with a half field of 38.19 to 12.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 2.88491 | 38.1871 | 13.6977 | 2.7747 | 4.4073 | 0.891883 |
| 2 | 8.7829 | 3.83528 | 22.586 | 5.5507 | 8.1782 | 4.0264 | 0.887092 |
| 3 | 16.624 | 5.80155 | 12.0609 | 1.356 | 18.3203 | 2.4331 | 0.892199 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.96803 | 1 | 2.0114 / 39.5 | element 1 |
| 2 | 5.1439 | 1.983 | air | asphere |
| 3 | 8.48818 | 1.6 | 2.14 / 17 | element 2, asphere |
| 4 | 12.11534 | d4 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 4.6705 | 2.1 | 1.883 / 40.8 | element 3, asphere |
| 7 | -24.62172 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.94896 | 0.4769 | air |  |
| 9 | 19.35685 | 0.4 | 1.847 / 23.8 | element 5 |
| 10 | 17.99911 | 1.1441 | 1.70182 / 55.1 | element 6 |
| 11 | -14.69344 | d11 | air |  |
| 12 | 19.7252 | 1.52 | 1.68863 / 52.8 | element 7, asphere |
| 13 | -42.18457 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.48292 | 2.00953E-03 | -3.30942E-05 | 1.24549E-06 | -5.4188E-08 | 1.67552E-09 | -1.85749E-11 |
| 3 | 0 | 1.087E-04 | -2.7907E-06 | -1.43493E-07 | 7.79042E-09 | -1.15456E-10 | 1.05334E-12 |
| 6 | -0.217125 | -2.75317E-04 | -4.74567E-07 | -6.21732E-07 | 1.78573E-08 | 0 | 0 |
| 12 | 0 | -2.15884E-04 | -1.2625E-05 | 1.61643E-07 | 0 | 0 | 0 |
| 13 | 0 | 1.57166E-05 | -4.52204E-05 | 3.51251E-06 | -1.85418E-07 | 4.11986E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I-5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89195 | mm | 0.006 | printed | lens table of Example I-5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.1872 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example I-5 in text.md |
| f_2 | focal length | position 2 | 8.7829 | mm | 0.0351 | printed | lens table of Example I-5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88722 | mm | 0.006 | printed | lens table of Example I-5 in text.md |
| f_3 | focal length | position 3 | 16.624 | mm | 0.0665 | printed | lens table of Example I-5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89251 | mm | 0.006 | printed | lens table of Example I-5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
