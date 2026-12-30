# Zoom lens, 13 elements, 48.3 to 72.5 mm, f/2.5 to 2.97

- lens: US5914820A/embodiment-21
- source: US5914820A
- example: Embodiment 21 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.3 to 72.5
- f_number: 2.5 to 2.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 48.3 to 72.5 mm at f/2.5 to 2.97. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d25 |
|---|---|---|---|---|---|
| 1 | 72.5 | 2.97 | 3 | 20.859 | 6.619445 |
| 2 | 59 | 2.67 | 19.168 | 10.634 | 6.619589 |
| 3 | 48.3 | 2.5 | 38.462 | 2.5 | 6.619307 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 394.515 | 3 | 1.62041 / 60.29 | element 1 |
| 2 | 42.736 | 12 | air |  |
| 3 | 1340.77 | 2.5 | 1.62041 / 60.29 | element 2 |
| 4 | 148.339 | 0.1 | air |  |
| 5 | 88.727 | 6.5 | 1.5834 / 30.23 | element 3 |
| 6 | 2897.123 | d6 | air | asphere |
| 7 | 79.565 | 5 | 1.618 / 63.39 | element 4 |
| 8 | 987.596 | 3 | air |  |
| 9 | 68.314 | 3 | 1.84666 / 23.82 | element 5 |
| 10 | 38.82 | 2 | air |  |
| 11 | 44.052 | 6 | 1.618 / 63.39 | element 6 |
| 12 | -130.793 | d12 | air |  |
| 13 | 40.53 | 8 | 1.80518 / 25.43 | element 7 |
| 14 | 153.636 | 3 | 1.65446 / 33.86 | element 8 |
| 15 | 30.126 | 12 | air |  |
| 16 | -120.615 | 4 | 1.84666 / 23.82 | element 9 |
| 17 | 63.866 | 14 | air |  |
| 18 | -175.064 | 5.6 | 1.62041 / 60.29 | element 10 |
| 19 | -56.865 | 0.1 | air |  |
| 20 | 119.748 | 8.2 | 1.5168 / 64.2 | element 11 |
| 21 | -158.512 | 0.1 | air |  |
| 22 | 63.645 | 9 | 1.5168 / 64.2 | element 12 |
| 23 | 793.405 | 5 | air |  |
| 24 | infinity | 40 | 1.5168 / 64.2 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -5.7067E-07 | -1.3108E-10 | 2.6152E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 6 is printed as 0.26152 x 10^-10 and was read as x 10^-12: with the printed power
  the rays at the edge of the full aperture miss the focus by 11 mm at the long end. The sister
  lenses have A8 of this smaller size. Its sign is not sure.
- The text has lost the label of r19, not its number.
- The last block is a prism that combines the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
