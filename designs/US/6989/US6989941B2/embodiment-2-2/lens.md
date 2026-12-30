# Zoom lens, 8 elements, 2.93 to 7.63 mm, f/1.03 to 1.94

- lens: US6989941B2/embodiment-2-2
- source: US6989941B2
- example: Embodiment 2-2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.93 to 7.63
- f_number: 1.03 to 1.94
- half_field_deg: 64 to 23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.93 to 7.63 mm at f/1.03 to 1.94, with a half field of 64 to
23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.93 | 1.03 | 64 | 11.26 | 8.01 | 1 | 4.071268 |
| 2 | 7.63 | 1.94 | 23 | 1.83 | 0.7 | 8.31 | 4.070218 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.317 | 0.75 | 1.834 / 37.2 | element 1 |
| 2 | 10.087 | 0.855 | air |  |
| 3 | 13.533 | 0.7 | 1.834 / 37.2 | element 2 |
| 4 | 6.363 | 4.256 | air |  |
| 5 | -14.084 | 1.064 | 1.69895 / 30.1 | element 3 |
| 6 | 10.468 | 2.842 | 1.92286 / 18.9 | element 4 |
| 7 | -58.89 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.23 | 5.324 | 1.48749 / 70.2 | element 5 |
| 10 | -54.617 | 0.1 | air |  |
| 11 | 10.274 | 3.124 | 1.58913 / 61.2 | element 6, asphere |
| 12 | infinity | 0.793 | air | asphere |
| 13 | -276.785 | 0.75 | 1.92286 / 18.9 | element 7 |
| 14 | 11.659 | 0.682 | air |  |
| 15 | 19.082 | 3.802 | 1.58913 / 61.2 | element 8 |
| 16 | -11.255 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 11 | -0.0903717 | -2.78287E-04 | 3.042504E-04 | -8.593563E-05 | 6.829582E-06 | 2.018911E-06 | -1.947234E-07 | -2.039004E-08 | -1.69177E-09 |
| 12 | 0 | -4.038494E-04 | 1.130303E-03 | -2.087437E-04 | 3.527649E-05 | 1.626573E-06 | -5.958696E-07 | -4.149633E-08 | 3.779334E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.93 | mm | 0.0117 | printed | Embodiment 2-2 in text.md |
| f_2 | focal length | position 2 | 7.63 | mm | 0.0305 | printed | Embodiment 2-2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has K = 1. The constant K of the table below is that
  number minus 1. Surface 12 is a plane with aspheric terms, so its printed K (-122.2300786) has no
  effect.
- The table was read by an AI from the text of the patent and traced before it was taken.
