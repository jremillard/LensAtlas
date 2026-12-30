# Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 5.15

- lens: US6992835B2/embodiment-3
- source: US6992835B2
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 14.86
- f_number: 2.85 to 5.15
- half_field_deg: 33.56 to 12.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 7 elements
and 5 aspheric surfaces. The focal length is 5.25 to 14.86 mm at f/2.85 to 5.15, with a half field
of 33.56 to 12.27 degrees. The table gives 3 positions.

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
| 1 | 5.25 | 2.85 | 33.56 | 11.274 | 4.529 | 1.000643 |
| 2 | 8.82 | 3.67 | 20.42 | 4.405 | 8.154 | 1.002295 |
| 3 | 14.86 | 5.15 | 12.27 | 0.3 | 14.286 | 1.003936 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.798 | 0.55 | 1.835 / 43 | element 1 |
| 2 | 6.071 | 1.597 | air |  |
| 3 | 114.492 | 1 | 1.5247 / 56.236 | element 2, asphere |
| 4 | 17.746 | 0.6 | air | asphere |
| 5 | 10.86 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 34.943 | d6 | air |  |
| 7 | 5.768 | 1.985 | 1.5247 / 56.236 | element 4, asphere |
| 8 | -20.077 | 0.1 | air | asphere |
| 9 | 5.717 | 1.575 | 1.755 / 52.3 | element 5 |
| 10 | -9.506 | 0.5 | 1.68893 / 31.2 | element 6 |
| 11 | 3.194 | d11 | air |  |
| 12 | 32.463 | 2 | 1.5247 / 56.236 | element 7, asphere |
| 13 | -10.11 | 1.3 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.2 | plate |
| 15 | infinity | 0.6 | air |  |
| 16 | infinity | 0.5 | 1.56883 / 56 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.06899E-04 | -6.40632E-05 | 4.35915E-06 | -9.25116E-08 |
| 4 | 0 | 5.72459E-04 | -6.87373E-05 | 4.72822E-06 | -1.21438E-07 |
| 7 | 0 | -4.71918E-04 | 2.27421E-06 | -2.90975E-06 | 7.7903E-07 |
| 8 | 0 | 5.52389E-04 | 4.85357E-06 | -1.80632E-06 | 1.10846E-06 |
| 12 | 0 | -9.10051E-04 | 6.96968E-05 | -4.94248E-06 | 1.3528E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 8.82 | mm | 0.0353 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
