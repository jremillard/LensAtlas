# Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7

- lens: US5786944A/embodiment-8
- source: US5786944A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 158
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 82 to 158 mm at f/4.6 to 5.7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 82 | 4.6 | not given | 5.025 | 17.495 | 29.015518 |
| 2 | 120 | 5.2 | not given | 13.271 | 7.239 | 55.004669 |
| 3 | 158 | 5.7 | not given | 18.355 | 1 | 80.021759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.753 | 7 | 1.691 / 54.75 | element 1 |
| 2 | -170.668 | 1.18 | air |  |
| 3 | -151.154 | 1.98 | 1.80741 / 31.59 | element 2 |
| 4 | 45.704 | d4 | air |  |
| 5 | infinity | 0.86 | air |  |
| 6 | -36.3 | 1 | 1.78831 / 47.32 | element 3, asphere |
| 7 | 1509.958 | 0.82 | air |  |
| 8 | infinity | 3.23 | air | stop |
| 9 | 265.691 | 3.35 | 1.48749 / 70.44 | element 4 |
| 10 | -16.318 | 0.5 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | -82.136 | 1.79 | 1.7985 / 22.6 | element 5, asphere |
| 13 | -24.995 | 0.94 | air |  |
| 14 | -17.066 | 0.8 | 1.805 / 40.97 | element 6 |
| 15 | -742.341 | d15 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.9419E-05 | 8.1732E-08 | -5.0904E-09 | 6.3079E-11 | -3.2886E-13 |
| 12 | 0 | -1.0528E-05 | 9.688E-08 | 2.0231E-09 | -2.6508E-11 | 2.6108E-13 |
| 15 | 0 | -3.3714E-05 | 3.5844E-07 | -8.0989E-09 | 1.3636E-10 | -7.8402E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 158 | mm | 0.632 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: d11 at the second position is printed as 5.328. The printed length of the lens
  (43.96) and the printed focal length (120.0) both ask for 7.239.
- Misprint corrected: A4 of surface 12 is printed as 0.10528e-4. With the minus sign the blur on the
  axis falls from 384 to 7 micrometers at 158 mm.
