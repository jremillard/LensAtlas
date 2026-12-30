# Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 4.88

- lens: US6992835B2/embodiment-4
- source: US6992835B2
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 14.86
- f_number: 2.85 to 4.88
- half_field_deg: 33.53 to 12.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 7 elements
and 4 aspheric surfaces. The focal length is 5.25 to 14.86 mm at f/2.85 to 4.88, with a half field
of 33.53 to 12.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.25 | 2.85 | 33.53 | 13.515 | 5.5 | 0.995592 |
| 2 | 8.83 | 3.64 | 20.46 | 5.431 | 9.232 | 1.000116 |
| 3 | 14.86 | 4.88 | 12.27 | 0.6 | 15.552 | 1.004838 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.508 | 0.55 | 1.835 / 43 | element 1 |
| 2 | 6.004 | 1.9 | air |  |
| 3 | -174.302 | 1 | 1.5247 / 56.236 | element 2 |
| 4 | 26.429 | 0.693 | air | asphere |
| 5 | 18.281 | 1.608 | 1.84666 / 23.8 | element 3 |
| 6 | -116.979 | d6 | air |  |
| 7 | 6.711 | 2.279 | 1.5247 / 56.236 | element 4, asphere |
| 8 | -25.957 | 0.1 | air | asphere |
| 9 | 5.875 | 1.771 | 1.7725 / 49.6 | element 5 |
| 10 | -7.713 | 0.5 | 1.68893 / 31.2 | element 6 |
| 11 | 3.361 | d11 | air |  |
| 12 | 38.438 | 2 | 1.5247 / 56.236 | element 7, asphere |
| 13 | -10.974 | 1.3 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | plate |
| 15 | infinity | 0.6 | air |  |
| 16 | infinity | 0.5 | 1.56883 / 56 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.17851E-04 | -7.85782E-06 | 3.88494E-07 | -2.33268E-08 |
| 7 | 0 | -2.78892E-04 | -1.10032E-05 | 1.35004E-06 | 9.50839E-08 |
| 8 | 0 | 4.88995E-04 | -1.34588E-05 | 2.55035E-06 | 1.91537E-07 |
| 12 | 0 | -8.10182E-04 | 5.23066E-05 | -3.71469E-06 | 1.06517E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 8.83 | mm | 0.0353 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
