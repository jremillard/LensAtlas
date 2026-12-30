# Zoom lens, 7 elements, 5.25 to 14.86 mm, f/2.85 to 5.17

- lens: US6992835B2/embodiment-1
- source: US6992835B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.25 to 14.86
- f_number: 2.85 to 5.17
- half_field_deg: 33.53 to 12.42
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 7 elements
and 6 aspheric surfaces. The focal length is 5.25 to 14.86 mm at f/2.85 to 5.17, with a half field
of 33.53 to 12.42 degrees. The table gives 3 positions.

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
| 1 | 5.25 | 2.85 | 33.53 | 10.681 | 4.241 | 1.006173 |
| 2 | 8.84 | 3.71 | 20.57 | 4.29 | 8.031 | 1.011064 |
| 3 | 14.86 | 5.17 | 12.42 | 0.5 | 14.427 | 0.9969564 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 620.453 | 0.55 | 1.6968 / 55.5 | element 1 |
| 2 | 5.5 | 0.847 | air |  |
| 3 | 9.271 | 1 | 1.5247 / 56.236 | element 2, asphere |
| 4 | 5.835 | 1 | air | asphere |
| 5 | 8.224 | 1.368 | 1.8061 / 33.3 | element 3 |
| 6 | 26.403 | d6 | air |  |
| 7 | 5.967 | 2.248 | 1.5247 / 56.236 | element 4, asphere |
| 8 | -14.376 | 0.2 | air | asphere |
| 9 | 5.554 | 1.487 | 1.834 / 37.3 | element 5 |
| 10 | -15.338 | 0.5 | 1.78472 / 25.7 | element 6 |
| 11 | 3.183 | d11 | air |  |
| 12 | 12.692 | 1.983 | 1.5247 / 56.236 | element 7, asphere |
| 13 | -15.994 | 1.1 | air | asphere |
| 14 | infinity | 0.7 | 1.44524 / 27.7 | plate |
| 15 | infinity | 0.6 | air |  |
| 16 | infinity | 0.5 | 1.56883 / 56 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.03034E-03 | -7.88083E-05 | 6.96294E-06 | -1.47155E-07 |
| 4 | 0 | 1.0E-04 | -9.68635E-05 | 8.15844E-06 | -2.41075E-07 |
| 7 | 0 | -9.17554E-04 | 6.15719E-07 | -7.55999E-06 | 9.12229E-07 |
| 8 | 0 | -3.76849E-05 | 1.68281E-05 | -8.68074E-06 | 1.20926E-06 |
| 12 | 0 | -9.01211E-04 | 1.13451E-04 | -7.78351E-06 | 1.90649E-07 |
| 13 | 0 | -4.32058E-04 | 6.6645E-05 | -4.44144E-06 | 1.03362E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.25 | mm | 0.021 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 8.84 | mm | 0.0354 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 4 is printed as -0.417851 x 10^-3, the very number of embodiment 4, and does not
  fit: at the longest focal length the light would miss the focus by 1 mm. The value 1.0 x 10^-4
  used here is calculated: with it the light spot on the axis is at most 4 micrometers at all three
  positions.
- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
