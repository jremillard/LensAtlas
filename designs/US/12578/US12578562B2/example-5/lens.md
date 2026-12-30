# Zoom lens, 16 elements, 18.55 to 48.40001 mm, f/2.91 to 4.12

- lens: US12578562B2/example-5
- source: US12578562B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.55 to 48.40001
- f_number: 2.91 to 4.12
- half_field_deg: 49.475 to 18.4575
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and 4 aspheric surfaces. The focal length is
18.55 to 48.40001 mm at f/2.91 to 4.12, with a half field of 49.48 to 18.46 degrees. The table gives
2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d17 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 2.91 | 49.475 | 38.74338 | 8.57407 | 2.01695 | 8.14332 | 2.96088 | 20.351444 |
| 2 | 48.40001 | 4.12 | 18.4575 | 1.50036 | 10.83209 | 1.74095 | 0 | 5.96253 | 49.945013 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.3788 | 2.8 | 1.7431 / 49.44 | element 1, asphere |
| 2 | 17.1763 | 13.362 | air | asphere |
| 3 | -452.0642 | 2 | 1.49782 / 82.57 | element 2 |
| 4 | 29.1118 | 7.1 | 1.8 / 29.84 | element 3 |
| 5 | 99.4101 | d5 | air |  |
| 6 | 91.9942 | 1.1 | 1.78472 / 25.64 | element 4 |
| 7 | 50.8704 | 3.8 | 1.5168 / 64.13 | element 5 |
| 8 | -60.5653 | d8 | air |  |
| 9 | 32.8199 | 5.2 | 1.5168 / 64.13 | element 6 |
| 10 | -48.6591 | 1.1 | 1.66755 / 41.87 | element 7 |
| 11 | 265.9956 | d11 | air |  |
| 12 | infinity | 2.687 | air | stop |
| 13 | -53.745 | 1.2 | 1.83481 / 42.73 | element 8 |
| 14 | 66.3134 | 0.2 | air |  |
| 15 | 43.7109 | 3.4 | 1.72825 / 28.38 | element 9 |
| 16 | -154.9801 | 1.5 | air |  |
| 17 | infinity | d17 | air | second stop |
| 18 | 87.5765 | 5.9 | 1.49782 / 82.57 | element 10 |
| 19 | -23.9396 | 1.1 | 1.95375 / 32.33 | element 11 |
| 20 | -38.0021 | 0.2 | air |  |
| 21 | 28.0976 | 1.1 | 1.95375 / 32.33 | element 12 |
| 22 | 19.4681 | 6.2 | 1.49782 / 82.57 | element 13 |
| 23 | -95.1629 | d23 | air |  |
| 24 | 50.2834 | 4.3 | 1.80809 / 22.74 | element 14 |
| 25 | -35.1704 | 1.1 | 1.90366 / 31.27 | element 15 |
| 26 | 34.1702 | 5.42939 | air |  |
| 27 | -34.1324 | 1.6 | 1.82098 / 42.5 | element 16, asphere |
| 28 | -64.9656 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.71101E-06 | 1.2606E-09 | 4.60876E-12 | -6.89613E-15 |
| 2 | -1 | 7.33565E-06 | -7.30032E-10 | -1.36898E-11 | 1.28740E-13 |
| 27 | 0 | -2.56022E-05 | 1.92542E-07 | -1.423E-09 | 8.01684E-12 |
| 28 | 0 | -3.62729E-06 | 1.98569E-07 | -1.03741E-09 | 4.87457E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 20.351 | mm | 0.0814 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 48.40001 | mm | 0.194 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the table prints 98.95 degrees for the wide end only. Image heights are 19.991 and 21.7 mm.
