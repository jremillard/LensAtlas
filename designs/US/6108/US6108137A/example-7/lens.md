# Zoom lens, 7 elements, 32.501 to 61.215 mm, f/3.7

- lens: US6108137A/example-7
- source: US6108137A
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 32.501 to 61.215
- f_number: 3.7
- half_field_deg: 34.3 to 19.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 32.501 to 61.215 mm at f/3.7, with a half field of 34.3 to
19.09 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 32.5005 | 3.7 | 34.305 | 1.5146 | 9.868 | 8.233893 |
| 2 | 37.8647 | 3.7 | 29.625 | 3.4586 | 7.7135 | 12.252107 |
| 3 | 50.5864 | 3.7 | 22.77 | 5.8346 | 4.222 | 22.129844 |
| 4 | 61.2149 | 3.7 | 19.09 | 7.0978 | 2.2718 | 30.513431 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.7525 | 1.136 | 1.834 / 37.35 | element 1 |
| 2 | -45.0155 | 0.126 | air |  |
| 3 | 21.8849 | 5.049 | 1.48749 / 70.45 | element 2 |
| 4 | -44.1037 | d4 | air |  |
| 5 | infinity | 2.524 | air | stop |
| 6 | -15.5003 | 2.651 | 1.62041 / 60.35 | element 3 |
| 7 | -33.75 | 2.84 | air |  |
| 8 | 40.4452 | 1.01 | 1.7552 / 27.53 | element 4 |
| 9 | 16.4018 | 4.733 | 1.6935 / 50.77 | element 5 |
| 10 | -20.9607 | d10 | air | asphere |
| 11 | -33.431 | 2.524 | 1.80518 / 25.46 | element 6, asphere |
| 12 | -29.6758 | 2.777 | air |  |
| 13 | -14.6741 | 1.136 | 1.6516 / 58.44 | element 7 |
| 14 | 140.6212 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.292 | 4.4948E-05 | 8.10133E-08 | -1.19523E-09 | 4.15271E-12 |
| 11 | -0.0722 | 3.48076E-05 | 8.51815E-08 | -6.72791E-10 | 3.91672E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5005 | mm | 0.13 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 37.8647 | mm | 0.151 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 50.5864 | mm | 0.202 | printed | lens table of Example 7 in text.md |
| f_4 | focal length | position 4 | 61.2149 | mm | 0.245 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.2345 | mm | 0.0329 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.2526 | mm | 0.049 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.1307 | mm | 0.0885 | printed | lens table of Example 7 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 30.5145 | mm | 0.122 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
