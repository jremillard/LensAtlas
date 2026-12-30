# Miniature camera lens, 9 elements, 3.998 mm, f/2.29

- lens: US11966027B2/embodiment-1
- source: US11966027B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.998
- f_number: 2.29
- half_field_deg: 45.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 3.998 mm at f/2.29, with a
half field of 45.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.142 | air | stop |
| 2 | -9.226 | 0.69 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 1.985 | 0.161 | air | 2 in the patent, asphere |
| 4 | 1.79 | 1.665 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.591 | 0.168 | air | 4 in the patent, asphere |
| 6 | -7.507 | 0.23 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | -4.682 | 0.278 | air | 6 in the patent, asphere |
| 8 | 11.039 | 0.206 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 23.748 | 0.079 | air | 8 in the patent, asphere |
| 10 | 12.957 | 0.473 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -4.279 | 0.791 | air | 10 in the patent, asphere |
| 12 | 5.079 | 0.262 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -346.748 | 0.613 | air | 12 in the patent, asphere |
| 14 | -7.688 | 0.281 | 1.6359 / 23.82 | 13 in the patent, element 7, asphere |
| 15 | 3.736 | 0.08 | air | 14 in the patent, asphere |
| 16 | 10.279 | 1.013 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | -1.726 | 0.309 | air | 16 in the patent, asphere |
| 18 | 2.125 | 0.362 | 1.661 / 20.53 | 17 in the patent, element 9, asphere |
| 19 | 1.157 | 1.047 | air | 18 in the patent, asphere |
| 20 | infinity | 0.278 | 1.5168 / 64.2 | 19 in the patent |
| 21 | infinity | 0.979 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 6.1494 | 0.066329 | -0.033705 | 0.015513 | -0.0059811 | 0.0018006 | -0.00038746 | 5.4869e-05 | -4.5476e-06 | 1.6615e-07 |
| 3 | 0.76862 | 0.015861 | 0.054983 | -0.14663 | 0.20324 | -0.18903 | 0.11347 | -0.041312 | 0.0081535 | -0.00063059 |
| 4 | -2.0751 | -0.0082259 | 0.05784 | -0.077528 | 0.068314 | -0.026041 | -0.013033 | 0.020221 | -0.0089281 | 0.0014468 |
| 5 | 5.9505 | -0.014052 | 0.080657 | -0.37538 | 1.5439 | -3.947 | 5.9697 | -5.4199 | 2.7464 | -0.59403 |
| 6 | -99 | 0.0085635 | 0.034419 | -0.12283 | 0.94859 | -3.2121 | 5.4524 | -5.1777 | 2.6711 | -0.5845 |
| 7 | -99 | -0.038537 | 0.11362 | -0.068742 | 0.0057931 | -0.070356 | 0.14674 | -0.049275 | -0.025938 | 0.011102 |
| 8 | -19.828 | 0.068596 | -0.37512 | 0.85529 | -0.95443 | 0.33548 | 0.45694 | -0.66597 | 0.34855 | -0.06909 |
| 9 | 98.061 | 0.080765 | -0.58147 | 1.3804 | -1.4024 | 0.37214 | 0.57824 | -0.66242 | 0.2876 | -0.048083 |
| 10 | 92.8 | 0.027774 | -0.30191 | 0.73851 | -0.69446 | 0.092204 | 0.36067 | -0.32564 | 0.11916 | -0.016641 |
| 11 | 6.6543 | -0.060756 | -0.011885 | 0.10913 | -0.25671 | 0.4221 | -0.45912 | 0.30534 | -0.11216 | 0.017501 |
| 12 | 9.8268 | -0.04202 | -0.098069 | 0.12944 | -0.13155 | 0.12641 | -0.085755 | 0.032958 | -0.0060281 | 0.00033056 |
| 13 | 99 | 0.03426 | -0.13141 | 0.14696 | -0.10596 | 0.066336 | -0.029693 | 0.0054499 | 0.00082065 | -0.00033022 |
| 14 | -30.973 | 0.027438 | -0.11544 | 0.17283 | -0.13812 | 0.065202 | -0.017314 | 0.0017855 | 0.00018795 | -4.4356e-05 |
| 15 | -0.84198 | -0.029577 | -0.048996 | 0.076132 | -0.066914 | 0.041639 | -0.017738 | 0.0047498 | -0.00071345 | 4.6102e-05 |
| 16 | 17.15 | 0.0042985 | 0.013844 | -0.047175 | 0.034936 | -0.0076947 | -0.0024792 | 0.0016814 | -0.00033114 | 2.282e-05 |
| 17 | -1.7517 | 0.027517 | 0.019538 | -0.051449 | 0.047014 | -0.027776 | 0.011493 | -0.0031368 | 0.00049435 | -3.3519e-05 |
| 18 | -15.819 | -0.053391 | -0.007131 | -0.0056015 | 0.0056276 | -0.0010439 | -0.00030556 | 0.00015121 | -2.1451e-05 | 1.02e-06 |
| 19 | -4.9604 | -0.031825 | -0.014311 | 0.013099 | -0.0048106 | 0.0010472 | -0.00014364 | 1.2264e-05 | -5.9875e-07 | 1.2825e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.998 | mm | 0.016 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 3.142 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
