# Zoom lens, 13 elements, 8.16 to 56 mm, f/2.8

- lens: US5966245A/embodiment-4
- source: US5966245A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 56
- f_number: 2.8
- half_field_deg: 27.75 to 3.95
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
2 aspheric surfaces. The focal length is 8.16 to 56 mm at f/2.8, with a half field of 27.75 to 3.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.8 | 27.75 | 1.5 | 34.022 | 2.545 | 0.2 | 4.482654 |
| 2 | 20.07 | 2.8 | 11.1 | 18.955 | 16.57 | 1.301 | 1.436 | 4.488255 |
| 3 | 56 | 2.8 | 3.95 | 33.529 | 2 | 1.662 | 1.065 | 4.493515 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.8042 | 1.6 | 1.85504 / 23.78 | element 1 |
| 2 | 54.8396 | 5.5 | 1.57098 / 71.3 | element 2 |
| 3 | -213.9098 | 0.2 | air |  |
| 4 | 37.2379 | 4 | 1.57098 / 71.3 | element 3 |
| 5 | 95.3887 | d5 | air |  |
| 6 | 148.7751 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 15.5841 | 5.6681 | air |  |
| 8 | -55.3588 | 1 | 1.59446 / 68.3 | element 5 |
| 9 | 49.9381 | 0.2 | air |  |
| 10 | 23.8741 | 2 | 1.85504 / 23.78 | element 6 |
| 11 | 92.611 | 2.9929 | air |  |
| 12 | -27.3377 | 1 | 1.62032 / 63.39 | element 7 |
| 13 | 73.8028 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 19.7703 | 3.8956 | 1.59446 / 68.3 | element 8 |
| 16 | -23.0023 | 0.7798 | air | asphere |
| 17 | -15.3244 | 1 | 1.83945 / 42.72 | element 9 |
| 18 | -85.7764 | d18 | air |  |
| 19 | 63.9107 | 3.3787 | 1.79196 / 47.38 | element 10 |
| 20 | -25.2681 | 0.2 | air |  |
| 21 | 20.371 | 3.8509 | 1.62032 / 63.39 | element 11 |
| 22 | -12.022 | 1 | 1.70605 / 30.11 | element 12 |
| 23 | -93.529 | d23 | air |  |
| 24 | 9.8017 | 1.8 | 1.67158 / 33.04 | element 13, asphere |
| 25 | 5.8851 | 5.13 | air |  |
| 26 | infinity | 5 | 1.51825 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 4.322E-05 | -1.5285E-08 | -3.5514E-09 |
| 24 | 0 | 1.3948E-09 | -1.8048E-07 | 1.1347E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 20.07 | mm | 0.0803 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A6 of surface 24 is printed as -0.18048 x 10^-6. Without the minus sign the picture on the axis
  would be a little sharper (1.4 in place of 2.3 um), which is no proof. The printed number is kept.
