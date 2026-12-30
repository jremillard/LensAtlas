# Zoom lens, 7 elements, 4.5 to 13.5 mm, f/2.5 to 4.5

- lens: US6515804B2/embodiment-1
- source: US6515804B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 13.5
- f_number: 2.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 2 aspheric surfaces. The focal length is 4.5 to 13.5 mm at f/2.5 to 4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.5 | 13.21458 | 1.99998 | 0.66093 | 0.5203396 |
| 2 | 7.8 | not given | 6.00621 | 5.88825 | 0.43631 | 0.4972991 |
| 3 | 13.5 | 4.5 | 1.51417 | 11.91608 | 0.48 | 0.5150424 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8543 | 1 | 1.79952 / 42.22 | element 1 |
| 2 | 6.1958 | 3.4996 | air |  |
| 3 | -171.9549 | 0.9 | 1.7725 / 49.6 | element 2 |
| 4 | 16.0002 | 0.2 | air |  |
| 5 | 8.3659 | 2.1 | 1.84666 / 23.78 | element 3 |
| 6 | 14.3488 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 13.2553 | 2.4895 | 1.58913 / 61.14 | element 4, asphere |
| 9 | -11.7815 | 0.3 | air |  |
| 10 | 3.9752 | 2 | 1.72916 / 54.68 | element 5 |
| 11 | 8.1724 | 0.5 | 1.80518 / 25.42 | element 6 |
| 12 | 2.7681 | d12 | air |  |
| 13 | -33.8473 | 2.6465 | 1.58913 / 61.14 | element 7 |
| 14 | -6.2193 | d14 | air | asphere |
| 15 | infinity | 0.8 | 1.51633 / 64.14 | filter |
| 16 | infinity | 1 | 1.54771 / 62.84 | filter |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 19 | infinity | 1.2 | air |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.8156E-04 | -5.8117E-06 | 3.8921E-07 | 2.1239E-08 |
| 14 | 0 | 1.327E-03 | -6.0317E-05 | 3.8903E-06 | -8.4104E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.5 | mm | 0.054 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
