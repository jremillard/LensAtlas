# Zoom lens, 16 elements, 7.14 to 49.03 mm, f/2.5 to 3.66

- lens: US6404561B1/example-4
- source: US6404561B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.14 to 49.03
- f_number: 2.5 to 3.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 16 elements and 4
aspheric surfaces. The focal length is 7.14 to 49.03 mm at f/2.5 to 3.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d24 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.14 | 2.5 | 0.9 | 20.871 | 1.806 | 3.002 | 0.5 | 2.415248 |
| 2 | 20.01 | 3.03 | 24.171 | 5.426 | 1.837 | 1.3 | 9.743 | 2.42091 |
| 3 | 49.03 | 3.66 | 43.681 | 0.6 | 3.682 | 12.24 | 7.994 | 2.38789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.111 | 1.4 | 1.7985 / 22.6 | element 1 |
| 2 | 85.39 | 4.303 | 1.4931 / 83.58 | element 2 |
| 3 | -1831.972 | 0.1 | air |  |
| 4 | 43.431 | 4.988 | 1.4931 / 83.58 | element 3 |
| 5 | 130.083 | d5 | air |  |
| 6 | 35.035 | 1.2 | 1.7545 / 51.57 | element 4 |
| 7 | 10.04 | 4.791 | air |  |
| 8 | -96.605 | 1.1 | 1.7545 / 51.57 | element 5 |
| 9 | 15.175 | 1.925 | air |  |
| 10 | 25.398 | 3.981 | 1.84666 / 23.82 | element 6, asphere |
| 11 | -43.373 | 1.258 | air | asphere |
| 12 | -15.932 | 1 | 1.48749 / 70.44 | element 7 |
| 13 | -134.899 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 11.251 | 2.129 | 1.7545 / 51.57 | element 8 |
| 16 | 422.558 | 4.585 | air |  |
| 17 | -39.509 | 1.5 | 1.70395 / 26.41 | element 9, asphere |
| 18 | 12.891 | 0.596 | air | asphere |
| 19 | 12.874 | 2.614 | 1.48749 / 70.44 | element 10 |
| 20 | -14.24 | d20 | air |  |
| 21 | -8157.937 | 0.8 | 1.71649 / 25.74 | element 11 |
| 22 | 13.228 | 0.445 | air |  |
| 23 | 13.631 | 1.919 | 1.48749 / 70.44 | element 12 |
| 24 | 668.856 | d24 | air |  |
| 25 | 31.322 | 1.691 | 1.7985 / 22.6 | element 13 |
| 26 | 217.261 | d26 | air |  |
| 27 | 18.461 | 4.643 | 1.7985 / 22.6 | element 14 |
| 28 | -11.955 | 0.46 | 1.83724 / 30.17 | element 15 |
| 29 | 21.532 | 1 | air |  |
| 30 | infinity | 3 | 1.5168 / 64.2 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.4767E-05 | 6.3939E-08 | -1.5659E-09 |
| 11 | 0 | -1.1239E-05 | -5.0907E-08 | -2.0881E-09 |
| 17 | 0 | -5.3164E-04 | 1.1706E-05 | -1.3639E-07 |
| 18 | 0 | -2.393E-04 | 1.4046E-05 | -1.5638E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.14 | mm | 0.0286 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 20.01 | mm | 0.08 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 49.03 | mm | 0.196 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 11 is printed without its minus sign (43.373); only -43.373 gives the
  printed focal lengths at all positions.
- A4 of surface 11 is printed as -0.11239 x 10^-3 and A6 as -0.50907 x 10^-4. They were read with
  10^-4 and 10^-7: of all powers of ten only these make the rays meet over the whole aperture at all
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
