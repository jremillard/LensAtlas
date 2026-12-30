# Zoom lens, 7 elements, 24.7 to 48.5 mm, f/3.6 to 4.6

- lens: US5381268A/embodiment-2
- source: US5381268A
- example: Embodiment 2, table 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 3.6 to 4.6
- half_field_deg: 42.15 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide angle zoom lens". It has 7 elements
and 1 aspheric surface. The focal length is 24.7 to 48.5 mm at f/3.6 to 4.6, with a half field of
42.15 to 23.8 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 3.6 | 42.15 | 26.084 | 0 | 35.8394 |
| 2 | 35 | not given | not given | 11.0961 | 4.5 | 39.4375 |
| 3 | 48.5 | 4.6 | 23.8 | 1.0914 | 8 | 46.5517 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.309 | 1.8 | 1.64 / 60 | element 1 |
| 2 | 17.85 | 10.59 | air | asphere |
| 3 | 24.351 | 3 | 1.80458 / 25.5 | element 2 |
| 4 | 33.427 | d4 | air |  |
| 5 | 28.919 | 3 | 1.744 / 45 | element 3 |
| 6 | -466.108 | 3 | air |  |
| 7 | 21.988 | 4 | 1.72 / 50.2 | element 4 |
| 8 | -90.342 | 0.4 | air |  |
| 9 | -41.802 | 4.5 | 1.86074 / 23 | element 5 |
| 10 | 19.621 | 1.1 | air |  |
| 11 | 128.003 | 1.2 | 1.84042 / 43.3 | element 6 |
| 12 | 17.045 | 4.5 | 1.59507 / 35.5 | element 7 |
| 13 | -19.767 | d13 | air |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | -0.2 | 6.4786E-03 | 6.2265E-06 | -4.5025E-09 | 4.0713E-11 | -8.7527E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Embodiment 2, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 35.8394 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.4375 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Embodiment 2, table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 46.5517 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which k = 1 is a sphere; its k is reduced by 1 here.
- Surface 2 also has a term with y² , so its radius on the axis differs from the printed one.
- Surface 14 is a fixed stop that only cuts off outer rays (radius printed as .000, a plane). The
  aperture stop lies between the lenses of surfaces 5-6 and 7-8, without a number.
- d4 of the first position is printed as 24.0840. Used here: 26.0840. With it the focal length is
  24.700 and the image distance 35.839, both as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
