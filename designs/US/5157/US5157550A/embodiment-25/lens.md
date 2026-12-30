# Vari-focal lens, 7 elements, 7 to 21 mm, f/4

- lens: US5157550A/embodiment-25
- source: US5157550A
- example: Embodiment 25, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 4
- half_field_deg: 30.3 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 1 aspheric surface. The focal length is 7 to 21 mm at f/4, with a half field of 30.3
to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 4 | 30.3 | 32.632 | 0.6 | 0.8 | 17.15723 |
| 2 | 12 | 4 | not given | 16.134 | 11.893 | 6.004 | 17.15784 |
| 3 | 21 | 4 | 10.9 | 4.507 | 12.94 | 16.584 | 17.15797 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3307 | 1 | 1.7725 / 49.66 |  |
| 2 | 9.2878 | 3.4 | air |  |
| 3 | 22.3754 | 3.6 | 1.80518 / 25.43 | asphere |
| 4 | 182.6498 | 1 | 1.7725 / 49.66 |  |
| 5 | 9.6921 | d5 | air |  |
| 6 | 31.1842 | 2.8 | 1.60311 / 60.7 |  |
| 7 | -94.2051 | d7 | air |  |
| 8 | 32.2391 | 1 | 1.80518 / 25.43 |  |
| 9 | 12.4066 | 5.8 | 1.6968 / 55.52 |  |
| 10 | -21.7625 | d10 | air |  |
| 11 | infinity | 3 | air | stop |
| 12 | -5.9364 | 1.6 | 1.49216 / 57.5 |  |
| 13 | -6.8832 | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.9237E-05 | 5.1699E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first focal length is printed as 6 in the table of spaces and as 7 in the heading. The lens
  gives 7.0000.
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
