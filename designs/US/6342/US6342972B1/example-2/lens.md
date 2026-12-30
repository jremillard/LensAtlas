# Zoom lens, 12 elements, 29.1 to 131.497 mm, f/4.49 to 12.4

- lens: US6342972B1/example-2
- source: US6342972B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131.497
- f_number: 4.49 to 12.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 12
elements and 6 aspheric surfaces. The focal length is 29.1 to 131.497 mm at f/4.49 to 12.4. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 29.1 | 4.492 | not given | 2 | 3.1451 | 9.0377 | 7.800169 |
| 2 | 61.999 | 6.668 | not given | 12.0749 | 2.7777 | 4.6757 | 28.153079 |
| 3 | 131.497 | 12.405 | not given | 15.1093 | 0.77 | 2.2023 | 72.899647 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2767.1061 | 1.55 | 1.497 / 81.54 | element 1 |
| 2 | -32.3862 | 0.1 | air | asphere |
| 3 | -39.8529 | 0.65 | 1.81612 / 32.05 | element 2 |
| 4 | 28.486 | 1.55 | 1.80518 / 25.42 | element 3 |
| 5 | 128.7841 | 0.1 | air |  |
| 6 | 16.7685 | 1.7154 | 1.788 / 47.37 | element 4, asphere |
| 7 | 38.4608 | d7 | air |  |
| 8 | -17.58 | 1 | 1.801 / 34.97 | element 5 |
| 9 | 10.3362 | 0.2806 | air |  |
| 10 | 12.209 | 1.7694 | 1.7847 / 26.29 | element 6 |
| 11 | -29.6855 | 0.9862 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.0341 | 2.3016 | 1.48749 / 70.23 | element 7 |
| 14 | -124.0422 | 0.4144 | air | asphere |
| 15 | -169000 | 1 | 1.80518 / 25.42 | element 8 |
| 16 | 12.0966 | 2.634 | 1.58267 / 46.42 | element 9 |
| 17 | -14.0589 | d17 | air | asphere |
| 18 | -9.4504 | 1 | 1.6968 / 55.53 | element 10, asphere |
| 19 | -14.5398 | 3.162 | 1.84666 / 23.78 | element 11 |
| 20 | -10.3182 | 0.3737 | air |  |
| 21 | -11.3431 | 1.2 | 1.741 / 52.64 | element 12, asphere |
| 22 | 152.4572 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.2732E-05 | -4.7938E-07 | 5.3188E-09 | -2.1765E-11 |
| 6 | 0 | 1.177E-05 | -2.8462E-07 | 2.4782E-09 | -2.7855E-12 |
| 14 | 0 | -2.0616E-04 | -1.6151E-06 | -1.8509E-07 | 4.2047E-09 |
| 17 | 0 | 3.7747E-04 | 2.447E-06 | 2.0211E-07 | -1.1586E-09 |
| 18 | 0 | 3.3814E-04 | 1.6817E-06 | -3.1906E-08 | 2.6054E-10 |
| 21 | 0 | -1.0182E-04 | -1.0148E-06 | 3.2467E-09 | 1.3932E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 61.999 | mm | 0.248 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.153 | mm | 0.113 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131.497 | mm | 0.526 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.899 | mm | 0.292 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 21 is garbled in the text (".times.1.0182-10 -4"). It is read as -1.0182e-4: rays
  then meet within 1 to 2 micrometers on the axis at all three positions, against 194 micrometers at
  the long end without it and 449 with a plus sign.
