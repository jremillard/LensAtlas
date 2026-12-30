# Zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91

- lens: US12000998B2/example-8
- source: US12000998B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.4 to 23.3
- f_number: 2.91
- half_field_deg: 57.588 to 42.4305
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Magnification-variable optical system, optical
apparatus, and method for manufacturing magnification-variable optical system". It has 16 elements
and 4 aspheric surfaces. The focal length is 14.4 to 23.3 mm at f/2.91, with a half field of 57.588
to 42.4305 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.588 | 19.3279 | 8.5296 | 20.4803 |
| 2 | 16 | 2.91 | 54.128 | 14.5264 | 8.0374 | 22.8718 |
| 3 | 18 | 2.91 | 50.3455 | 9.8351 | 7.3623 | 25.7862 |
| 4 | 23.3 | 2.91 | 42.4305 | 1.5 | 5.941 | 33.4872 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 342.7914 | 3 | 1.58887 / 61.13 | element 1, asphere |
| 2 | 16.1106 | 11.6048 | air | asphere |
| 3 | 49.2913 | 2 | 1.82098 / 42.5 | element 2 |
| 4 | 25.8983 | 11.3832 | air | asphere |
| 5 | -45.4837 | 1.5 | 1.49782 / 82.57 | element 3 |
| 6 | 54.3748 | 0.5376 | air |  |
| 7 | 38.8825 | 6.6444 | 1.635257 / 33.41 | element 4 |
| 8 | -91.9824 | d8 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 33.1746 | 1.1 | 1.963 / 24.11 | element 5 |
| 11 | 19.3866 | 4.3 | 1.654152 / 32.42 | element 6 |
| 12 | 119.3997 | d12 | air |  |
| 13 | 24.1338 | 1.1 | 1.84666 / 23.8 | element 7 |
| 14 | 17.5 | 6.2 | 1.511153 / 65.39 | element 8 |
| 15 | -363.4978 | 1.5 | air |  |
| 16 | infinity | 2.8214 | air | stop |
| 17 | -41.4313 | 1.1 | 1.95375 / 32.33 | element 9 |
| 18 | 27.1802 | 5.4 | 1.84666 / 23.8 | element 10 |
| 19 | -54.0998 | 0.3995 | air |  |
| 20 | infinity | -0.3 | air |  |
| 21 | 24.5452 | 6 | 1.49782 / 82.57 | element 11 |
| 22 | -55.5602 | 0.2 | air |  |
| 23 | 51.0776 | 1.1 | 1.83481 / 42.73 | element 12 |
| 24 | 17.5706 | 5 | 1.49782 / 82.57 | element 13 |
| 25 | 163.6668 | 0.2 | air |  |
| 26 | 37.0379 | 7 | 1.49782 / 82.57 | element 14 |
| 27 | -18.4013 | 1.1 | 1.83481 / 42.73 | element 15 |
| 28 | 86.5739 | 3.9979 | air |  |
| 29 | -60.3503 | 2 | 1.860999 / 37.1 | element 16, asphere |
| 30 | -50.2613 | d30 | air |  |
| 31 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 32 | infinity | 1.0688 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.19707E-05 | -1.76977E-08 | 1.6943E-11 | -8.85755E-15 | 1.9766E-18 |
| 2 | -1 | 7.01276E-06 | 2.77908E-08 | 3.97015E-11 | -5.16043E-13 | 6.2126E-16 |
| 4 | 0.3632 | 1.3478E-05 | -1.71246E-09 | 5.11129E-11 | 3.88045E-13 | 1.1914E-18 |
| 29 | 0 | -2.04742E-05 | -5.87424E-08 | 2.99693E-10 | -3.41851E-12 | 7.3793E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Example 8 in text.md |
| f_4 | focal length | position 4 | 23.3 | mm | 0.0932 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K: the patent prints a number that is K + 1. The file had 0.3632 on surface 2, the patent prints
  0, so K = -1.
