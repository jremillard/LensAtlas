# Zoom lens, 15 elements, 22.5 to 214.94 mm, f/4.6 to 7.2

- lens: US6010537A/embodiment-3
- source: US6010537A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 214.94
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 15 elements and 5 aspheric surfaces. The focal length is 22.5 to 214.94 mm at
f/4.6 to 7.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 0.858 | 14.126 | 4.775 | 4.047 | 18.101553 |
| 2 | 70.07 | 6.2 | not given | 22.154 | 6.354 | 0.1 | 4.835 | 41.551732 |
| 3 | 214.94 | 7.2 | not given | 40.664 | 0.631 | 0.58 | 3.318 | 67.101554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.115 | 0.85 | 1.8335 / 21 | element 1 |
| 2 | 49.652 | 6.692 | 1.4931 / 83.58 | element 2 |
| 3 | 1351.225 | 0.1 | air |  |
| 4 | 44.8 | 4.254 | 1.4931 / 83.58 | element 3 |
| 5 | 96.785 | d5 | air |  |
| 6 | 35.557 | 0.85 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 12.555 | 5.826 | air |  |
| 8 | -38.037 | 0.85 | 1.7725 / 49.77 | element 5 |
| 9 | 53.529 | 0.1 | air |  |
| 10 | 24.577 | 2.601 | 1.8335 / 21 | element 6 |
| 11 | -208.564 | 2.468 | air |  |
| 12 | -18.453 | 0.85 | 1.7545 / 51.57 | element 7 |
| 13 | -1321.161 | 0.1 | air |  |
| 14 | 39.994 | 1.004 | 1.7725 / 49.77 | element 8 |
| 15 | 51.421 | d15 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 14.027 | 3.681 | 1.4931 / 83.58 | element 9 |
| 18 | -550.07 | 0.1 | air |  |
| 19 | 12.779 | 4.5 | 1.4931 / 83.58 | element 10 |
| 20 | -56.499 | 0.867 | air |  |
| 21 | -32.009 | 2.058 | 1.834 / 37.05 | element 11, asphere |
| 22 | 49.01 | d22 | air | asphere |
| 23 | 27.407 | 2.594 | 1.48749 / 70.44 | element 12 |
| 24 | -43.211 | 2.579 | 1.8335 / 21 | element 13 |
| 25 | -89.26 | d25 | air |  |
| 26 | -27.032 | 2.611 | 1.84666 / 23.82 | element 14, asphere |
| 27 | -16.154 | 1.161 | air | asphere |
| 28 | -11.853 | 0.85 | 1.7545 / 51.57 | element 15 |
| 29 | -38.069 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 6.63928E-06 | -3.55615E-08 | 2.89514E-10 | -1.10335E-12 | 5.48797E-15 |
| 21 | 0 | 5.90762E-05 | 8.25729E-07 | -1.2752E-08 | -8.7916E-11 | 1.50204E-12 |
| 22 | 0 | 1.92234E-04 | 4.38661E-07 | 5.98185E-08 | -1.65655E-09 | 1.57128E-11 |
| 26 | 0 | -1.05538E-04 | -1.09109E-06 | 4.35034E-08 | -8.2295E-10 | 4.04134E-12 |
| 27 | 0 | -6.99478E-05 | -8.78854E-07 | 2.99047E-08 | -5.03612E-10 | 2.08829E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70.07 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 214.94 | mm | 0.86 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the plots of the lateral aberrations go up to this height.
