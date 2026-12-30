# Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.19

- lens: US7023624B2/embodiment-3
- source: US7023624B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.57
- f_number: 1.85 to 2.19
- half_field_deg: 30.3 to 3.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and imaging apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 9.57 mm at f/1.85 to
2.19, with a half field of 30.3 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.3 | 0.14 | 3.71 | 1.13 | 0.436537 |
| 2 | 4.32 | not given | not given | 2.63 | 1.22 | 0.53 | 1.039235 |
| 3 | 9.57 | 2.19 | 3.5 | 3.34 | 0.51 | 1.27 | 0.29373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.249 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 4.638 | 1.13 | 1.603112 / 60.6 | element 2 |
| 3 | -37.507 | 0.04 | air |  |
| 4 | 4.121 | 0.67 | 1.772499 / 49.6 | element 3 |
| 5 | 12.312 | d5 | air |  |
| 6 | 8.356 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.166 | 0.59 | air |  |
| 8 | -2.383 | 0.12 | 1.804 / 46.6 | element 5 |
| 9 | -16.695 | 0.18 | air |  |
| 10 | 2.654 | 0.47 | 1.84666 / 23.9 | element 6 |
| 11 | -5.273 | 0.12 | 1.834807 / 42.7 | element 7 |
| 12 | 4.137 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 1.662 | 0.57 | 1.6935 / 53.2 | element 8, asphere |
| 15 | 40.528 | 0.36 | air |  |
| 16 | 2.899 | 0.14 | 1.84666 / 23.9 | element 9 |
| 17 | 1.378 | 0.48 | air |  |
| 18 | 3.263 | 0.36 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -21.73 | 0.24 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 2.224 | 0.7 | 1.696797 / 55.5 | element 11 |
| 22 | -2.598 | 0.12 | 1.84666 / 23.9 | element 12 |
| 23 | -35.66 | 0.58 | air |  |
| 24 | infinity | 0.54 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.754631 | -2.73688E-05 | 1.2451E-03 | -1.65729E-04 | -1.574E-04 |
| 18 | -3.39218 | 6.69863E-03 | 1.73792E-03 | -2.65527E-03 | 1.0364E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.32 | mm | 0.0173 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 9.57 | mm | 0.0383 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_2` is 4.289 in the trace, printed 4.32. The patent prints the spaces with two decimals only,
  for a lens of 1 mm focal length. Rounding alone moves the focal length by about 0.5 percent. The
  space d20 and the last space together stay the same within 0.02 mm at all positions, and the light
  comes together sharply, so the table is right.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.