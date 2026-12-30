# Zoom lens, 8 elements, 2.94 to 7.64 mm, f/1 to 1.89

- lens: US6989941B2/embodiment-2-1
- source: US6989941B2
- example: Embodiment 2-1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.94 to 7.64
- f_number: 1 to 1.89
- half_field_deg: 64 to 23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.94 to 7.64 mm at f/1 to 1.89, with a half field of 64 to 23
degrees. The table gives 2 positions.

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
| 1 | 2.94 | 1 | 64 | 10.23 | 7.91 | 1 | 4.071158 |
| 2 | 7.64 | 1.89 | 23 | 1.88 | 0.7 | 8.21 | 4.062019 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.133 | 0.75 | 1.83481 / 42.7 | element 1 |
| 2 | 9.805 | 0.649 | air |  |
| 3 | 12.012 | 0.7 | 1.83481 / 42.7 | element 2 |
| 4 | 6.059 | 4.356 | air |  |
| 5 | -10.465 | 0.937 | 1.69895 / 30.1 | element 3 |
| 6 | 11.461 | 3.132 | 1.92286 / 18.9 | element 4 |
| 7 | -45.315 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 11.483 | 4.281 | 1.62041 / 60.3 | element 5 |
| 10 | -741.726 | 0.109 | air |  |
| 11 | 9.777 | 3.277 | 1.497 / 81.5 | element 6, asphere |
| 12 | infinity | 0.571 | air | asphere |
| 13 | 51.363 | 0.75 | 1.92286 / 18.9 | element 7 |
| 14 | 9.948 | 0.678 | air |  |
| 15 | 14.31 | 3.994 | 1.58913 / 61.2 | element 8 |
| 16 | -12.079 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 11 | -0.152 | -2.310907E-04 | 2.275012E-04 | -7.438302E-05 | 7.099849E-06 | 2.000679E-06 | -1.989522E-07 | -1.7456E-08 | -8.997591E-10 |
| 12 | 0 | -2.955954E-04 | 1.114541E-03 | -2.002991E-04 | 3.612408E-05 | 1.808953E-06 | -5.769186E-07 | -4.19317E-08 | 3.45247E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.94 | mm | 0.0118 | printed | Embodiment 2-1 in text.md |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | Embodiment 2-1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -0.2275012E-3 for A4 of surface 11. The minus sign is wrong: with it no picture
  is formed, without it the light is sharp over the whole field. Embodiment 2-2, a similar lens, has
  +0.3042504E-3.
- The patent uses a formula in which a sphere has K = 1. The constant K of the table below is that
  number minus 1. Surface 12 is a plane with aspheric terms, so its printed K (-122.222) has no
  effect.
- The table was read by an AI from the text of the patent and traced before it was taken.
