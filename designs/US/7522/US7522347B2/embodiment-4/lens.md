# Zoom lens, 8 elements, 6.42 to 18.49 mm, f/1.85 to 3.39

- lens: US7522347B2/embodiment-4
- source: US7522347B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.85 to 3.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.85 to 3.39. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.42 | 1.8487 | not given | 14.8239 | 1.928 | 3.3786 | 0.50009 |
| 2 | 11.0103 | 2.4557 | not given | 7.08722 | 6.27359 | 2.55161 | 0.50001 |
| 3 | 18.4896 | 3.392 | not given | 2.38201 | 11.86067 | 1.6 | 0.49964 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.4638 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 13.3687 | 0.4776 | 1.63494 / 23.22 | element 2 |
| 3 | 27.4986 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 7.4744 | 1.9063 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -21.411 | 0.0791 | air | asphere |
| 7 | 11.1522 | 1.7145 | 1.816 / 46.62 | element 4 |
| 8 | -11.6979 | 0.4 | 1.76182 / 26.52 | element 5 |
| 9 | 6 | 0.1 | 1.63494 / 23.22 | element 6 |
| 10 | 3.7931 | d10 | air | asphere |
| 11 | -18.53 | 0.5 | 1.497 / 81.54 | element 7, asphere |
| 12 | 43.8425 | 2.07054 | air |  |
| 13 | 49.7881 | 1.5213 | 1.83481 / 42.71 | element 8, asphere |
| 14 | -9.3 | d14 | air |  |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -6.4093 | 0 | 1.6769E-06 | -2.312E-08 |
| 3 | -2.4919 | 1.9423E-04 | 1.8515E-06 | -3.3639E-08 |
| 5 | -0.9686 | -3.9412E-05 | 0 | 0 |
| 6 | -70.1334 | 1.1578E-05 | 0 | 0 |
| 10 | 0 | -2.1909E-03 | 8.0659E-05 | -9.4134E-06 |
| 11 | 0 | -5.4322E-04 | 1.0884E-05 | 0 |
| 13 | 0 | -3.4682E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 11.0103 | mm | 0.044 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18.4896 | mm | 0.074 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the height y07 = 2.52 mm at seven tenths of the largest image height.
