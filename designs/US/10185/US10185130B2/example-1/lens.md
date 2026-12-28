# Zoom lens, 20 elements, 9.27 to 130.951 mm, f/3.62 to 5.8

- lens: US10185130B2/example-1
- source: US10185130B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 130.951
- f_number: 3.62 to 5.8
- half_field_deg: 42.35 to 3.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for manufacturing variable magnification optical system". It has 20 elements and
5 aspheric surfaces. The focal length is 9.27 to 130.951 mm at f/3.62 to 5.8, with a half field of
42.35 to 3.34 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d27 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27006 | 3.62 | 42.35293 | 1.99992 | 26.66183 | 1.50002 | 2.49955 | 13.849228 |
| 2 | 35.10507 | 4.86 | 12.26813 | 27.74462 | 8.84274 | 3.35186 | 19.42198 | 13.849704 |
| 3 | 130.95123 | 5.8 | 3.33615 | 49.07741 | 1.60231 | 1.50007 | 34.34914 | 13.84976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.5647 | 1.635 | 1.90366 / 31.27 | element 1 |
| 2 | 45.6913 | 7.6885 | 1.49782 / 82.57 | element 2 |
| 3 | -284.3669 | 0.1 | air |  |
| 4 | 44.855 | 4.5326 | 1.804 / 46.6 | element 3 |
| 5 | 209.3179 | d5 | air |  |
| 6 | 500 | 0.1 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 190.3219 | 1 | 1.883 / 40.66 | element 5 |
| 8 | 8.9187 | 4.3652 | air |  |
| 9 | -114.5251 | 4.6494 | 1.80809 / 22.74 | element 6 |
| 10 | -9.8911 | 1 | 1.85135 / 40.1 | element 7 |
| 11 | -141.3941 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 22.3603 | 1.7845 | 1.58913 / 61.22 | element 8 |
| 14 | 187.8269 | 0.2763 | air |  |
| 15 | 15.7519 | 1.9659 | 1.48749 / 70.31 | element 9 |
| 16 | -148.6118 | 1.8 | air |  |
| 17 | -28.8021 | 2.7134 | 1.90366 / 31.27 | element 10 |
| 18 | -9.8324 | 1 | 1.80139 / 45.46 | element 11 |
| 19 | 41.1794 | 1.8 | air | asphere |
| 20 | 37.0997 | 2.9939 | 1.59319 / 67.9 | element 12 |
| 21 | -10.2317 | 1 | 2.00069 / 25.46 | element 13 |
| 22 | -15.2899 | 0.1 | air |  |
| 23 | -37.4207 | 1.6662 | 1.85135 / 40.1 | element 14 |
| 24 | -4390.3946 | 5.9 | air | asphere |
| 25 | 15.4513 | 1 | 2.001 / 29.14 | element 15 |
| 26 | 10.6501 | 3.5906 | 1.618 / 63.34 | element 16 |
| 27 | -71.8553 | d27 | air |  |
| 28 | -69.6397 | 1 | 1.883 / 40.66 | element 17 |
| 29 | 20.2769 | 1.8596 | air |  |
| 30 | -24.0135 | 1 | 1.90265 / 35.73 | element 18 |
| 31 | -41.9476 | 0.2011 | air |  |
| 32 | 29.1388 | 2.4495 | 1.69895 / 30.13 | element 19 |
| 33 | -43.6887 | d33 | air |  |
| 34 | -46.1581 | 0.9998 | 1.58313 / 59.44 | element 20 |
| 35 | -30.3822 | d35 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -9.9044 | 2.59493E-05 | -1.90094E-08 | -1.65609E-09 | 1.17227E-11 | -3.3178E-14 |
| 11 | 10 | -5.42096E-05 | -3.10136E-07 | 1.12406E-09 | -6.77479E-11 | 0 |
| 19 | 0 | -9.95519E-06 | -1.63819E-07 | 7.91554E-09 | -7.12206E-11 | 0 |
| 24 | 0 | 6.12158E-05 | 9.54377E-08 | 7.65997E-09 | -1.66332E-10 | 0 |
| 35 | 0 | 4.40945E-05 | 4.55406E-08 | -1.64694E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27006 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.8495 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.35293 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 35.10507 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.85022 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 130.95123 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.85075 | mm | 0.0655 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
