# Projection lens, 13 elements, focal length 1, f/2.5

- lens: US7355799B2/example-1
- source: US7355799B2
- example: Table 1 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2.5, with a half field of 43.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d2 | d26 |
|---|---|---|---|---|---|---|
| 1 | 1 | 68.2028 | 2.5 | 43.5 | 0.3569 | -0.001728672 |
| 2 | 1 | 82.1354 | 2.5 | 43.5 | 0.3307 | -0.003944676 |
| 3 | 1 | 99.5442 | 2.5 | 43.5 | 0.3145 | -0.005887966 |
| 4 | 1 | 116.9275 | 2.5 | 43.5 | 0.3007 | -0.007268312 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.1859 | 0.8738 | 1.491 / 57.6 | element 1, asphere |
| 2 | -7.7554 | d2 | air | asphere |
| 3 | 8.839 | 0.2996 | 1.80518 / 25.4 | element 2 |
| 4 | 3.3607 | 2.3917 | air |  |
| 5 | -15.5949 | 0.2497 | 1.6779 / 55.3 | element 3 |
| 6 | 2.7925 | 1.6777 | 1.62004 / 36.3 | element 4 |
| 7 | -2.7925 | 0.2497 | 1.804 / 46.6 | element 5 |
| 8 | 11.413 | 6.7725 | air |  |
| 9 | infinity | 1.2857 | air |  |
| 10 | infinity | 1.2424 | air | stop |
| 11 | 3.2018 | 0.4656 | 1.84666 / 23.8 | element 6 |
| 12 | 17.138 | 0.9549 | air |  |
| 13 | -6.2251 | 0.1623 | 1.804 / 46.6 | element 7 |
| 14 | 2.2228 | 1.2433 | 1.497 / 81.6 | element 8 |
| 15 | -2.9177 | 0.035 | air |  |
| 16 | -4.4133 | 0.3595 | 1.491 / 57.6 | element 9, asphere |
| 17 | -11.2617 | 0.03 | air | asphere |
| 18 | 7.7554 | 1.1272 | 1.497 / 81.6 | element 10 |
| 19 | -1.981 | 0.1685 | 1.834 / 37.2 | element 11 |
| 20 | 3.9519 | 1.1185 | 1.51633 / 64.1 | element 12 |
| 21 | -4.6998 | 0.0512 | air |  |
| 22 | 10.5265 | 1.2645 | 1.497 / 81.6 | element 13 |
| 23 | -3.361 | 3.2855 | air |  |
| 24 | infinity | 1.4979 | 1.835 / 43 | glass block or cover glass |
| 25 | infinity | 3.5326 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7853E-02 | 1.2268E-02 | -2.6634E-03 | -3.0901E-04 | 1.771E-04 | -1.2011E-05 | -1.9649E-06 | 1.8421E-07 | 1.6701E-08 |
| 2 | -4.0091 | 1.7379E-02 | 8.9201E-03 | -2.242E-03 | -5.6856E-05 | 1.1109E-05 | -1.3933E-06 | 2.749E-06 | -6.3434E-08 | -6.7966E-08 |
| 16 | 0 | 0 | 1.7505E-02 | 0 | 1.0052E-03 | 0 | -7.1189E-04 | 0 | 4.5017E-04 | 0 |
| 17 | 0 | 0 | 1.7941E-02 | 0 | 5.141E-04 | 0 | -7.3609E-04 | 0 | 3.2936E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_4 | focal length | position 4 | 1 | mm | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- The four positions are the four projection distances of the table.
- Surface 9 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
