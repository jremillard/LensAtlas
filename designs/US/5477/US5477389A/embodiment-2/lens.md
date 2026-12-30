# Photographic lens, 8 elements, 3.8 mm, f/0.82

- lens: US5477389A/embodiment-2
- source: US5477389A
- example: Embodiment 2 in text.md
- type: photographic lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 0.82
- half_field_deg: 58.8
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast ultra-wide angle
lens system". It has 8 elements and 1 aspheric surface. The focal length is 3.8 mm at f/0.82, with a
half field of 58.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 8.56 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.469 | 2.05 | 1.7725 / 49.6 | element 1 |
| 2 | 8.717 | 4.54 | air |  |
| 3 | 41.163 | 1.88 | 1.83481 / 42.7 | element 2 |
| 4 | 9.288 | 2.78 | air |  |
| 5 | -42.341 | 1.13 | 1.67003 / 47.3 | element 3 |
| 6 | 6.943 | 6.04 | 1.71736 / 29.5 | element 4 |
| 7 | -24.852 | 17.12 | air |  |
| 8 | 96.974 | 4.73 | 1.6691 / 55.4 | element 5, asphere |
| 9 | -19.675 | 0.1 | air |  |
| 10 | 186.361 | 1 | 1.84666 / 23.8 | element 6 |
| 11 | 12.663 | 7.96 | 1.7725 / 49.6 | element 7 |
| 12 | -32.233 | 0.1 | air |  |
| 13 | 38.205 | 8.37 | 1.60311 / 60.7 | element 8 |
| 14 | -23.598 | 5 | air |  |
| 15 | infinity | 6 | 1.49782 / 66.8 | filter or cover plate |
| 16 | infinity | -0.0003518915 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -9.795E-05 | 1.0894E-07 | -1.1285E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 0 | mm | 0.01 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space behind surface 7 is 17.12, the patent text has 16.32. Only a change
  of this space gives both the printed focal length of 3.80 mm and the image on the last surface, as
  printed (F_B = d14 + d15 in glass); it is accurate to 0.01.
- The table was read by an AI from the text of the patent and traced before it was taken.
