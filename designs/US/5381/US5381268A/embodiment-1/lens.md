# Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.6 to 4.6

- lens: US5381268A/embodiment-1
- source: US5381268A
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 3.6 to 4.6
- half_field_deg: 42.2 to 23.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide angle zoom lens". It has 7 elements
and 1 aspheric surface. The focal length is 24.7 to 48.5 mm at f/3.6 to 4.6, with a half field of
42.2 to 23.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d14 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.2 | 24.4705 | 0 | 38.3706 |
| 2 | 35 | not given | not given | 10.4622 | 5 | 42.2165 |
| 3 | 48.5 | 4.6 | 23.95 | 1.1112 | 8 | 50.8108 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.163 | 1.8 | 1.64 / 60 | element 1 |
| 2 | 16.351 | 12.33 | air | asphere |
| 3 | 23.425 | 3 | 1.80458 / 25.5 | element 2 |
| 4 | 29.572 | d4 | air |  |
| 5 | 26.691 | 3 | 1.66755 / 42 | element 3 |
| 6 | -452.851 | 3 | air |  |
| 7 | 21.859 | 4 | 1.72 / 50.2 | element 4 |
| 8 | -335.716 | 0.5 | air |  |
| 9 | -47.06 | 4.5 | 1.86074 / 23 | element 5 |
| 10 | 18.585 | 0.9 | air |  |
| 11 | 68.945 | 1.2 | 1.84042 / 43.3 | element 6 |
| 12 | 21.066 | 4.5 | 1.59507 / 35.5 | element 7 |
| 13 | -20.536 | d13 | air |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | -0.225 | 4.8718E-03 | 3.1467E-06 | -1.0472E-08 | 3.7717E-11 | -2.5516E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.3706 | mm | 0.02 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.2165 | mm | 0.02 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.8108 | mm | 0.02 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which k = 1 is a sphere; its k is reduced by 1 here.
- Surface 2 also has a term with y² , so its radius on the axis differs from the printed one.
- Surface 14 is a fixed stop that only cuts off outer rays (radius printed as .000, a plane). The
  aperture stop lies between the lenses of surfaces 5-6 and 7-8, without a number.
- The table was read by an AI from the text of the patent and traced before it was taken.
