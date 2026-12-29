# Zoom lens, 16 elements, 7.9 to 75.7 mm, f/2.26 to 3.6

- lens: US6462886B1/example-2
- source: US6462886B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.9 to 75.7
- f_number: 2.26 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 16 elements and 4
aspheric surfaces. The focal length is 7.9 to 75.7 mm at f/2.26 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d31 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.9 | 2.26 | not given | 1 | 32.006 | 2.745 | 1 | 2.020363 |
| 2 | 34.7 | 3.17 | not given | 37.008 | 4.04 | 8.245 | 9.073 | 2.050743 |
| 3 | 75.7 | 3.6 | not given | 59.871 | 1.719 | 16.745 | 3.05 | 2.026814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.227 | 1 | 1.834 / 37.05 | element 1 |
| 2 | 59.336 | 6.09 | 1.4931 / 83.58 | element 2 |
| 3 | -832.771 | 0.1 | air |  |
| 4 | 58.402 | 5.2 | 1.4931 / 83.58 | element 3 |
| 5 | 1279.099 | d5 | air |  |
| 6 | 26.964 | 0.8 | 1.7545 / 51.57 | element 4, asphere |
| 7 | 10.468 | 7.529 | air |  |
| 8 | -20.877 | 2.023 | 1.80741 / 31.59 | element 5 |
| 9 | -18.539 | 0.8 | 1.6228 / 56.88 | element 6 |
| 10 | 27.615 | 0.386 | air |  |
| 11 | 23.782 | 4.399 | 1.84666 / 23.82 | element 7 |
| 12 | -29.259 | 0.549 | air |  |
| 13 | -21.92 | 0.8 | 1.7985 / 22.6 | element 8 |
| 14 | -218.797 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 9.384 | 4.302 | 1.4931 / 83.58 | element 9 |
| 17 | 130.301 | 1.487 | air |  |
| 18 | 9.294 | 2.785 | 1.4931 / 83.58 | element 10 |
| 19 | -168.781 | 0.332 | air |  |
| 20 | -34.617 | 0.8 | 1.70055 / 30.11 | element 11 |
| 21 | 10.967 | 0.27 | air |  |
| 22 | 9.767 | 1.344 | 1.7985 / 22.6 | element 12 |
| 23 | 14.3 | 0.616 | air |  |
| 24 | 48.723 | 0.8 | 1.744 / 44.93 | element 13, asphere |
| 25 | 16.655 | d25 | air | asphere |
| 26 | 19.722 | 1.874 | 1.7545 / 51.57 | element 14 |
| 27 | 6421.37 | 0.911 | air |  |
| 28 | -20.672 | 1.61 | 1.7545 / 51.57 | element 15 |
| 29 | -11.86 | 0.108 | air |  |
| 30 | -11.726 | 5.888 | 1.75 / 25.14 | element 16 |
| 31 | -22.987 | d31 | air | asphere |
| 32 | infinity | 3 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.0106E-05 | -1.3816E-09 | -9.3101E-11 |
| 24 | 0 | -7.2755E-04 | 4.2154E-06 | -2.7226E-07 |
| 25 | 0 | -1.744E-04 | 1.0051E-05 | -1.8599E-07 |
| 31 | 0 | -7.7314E-06 | -1.9224E-07 | 2.314E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 34.7 | mm | 0.139 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 75.7 | mm | 0.303 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
