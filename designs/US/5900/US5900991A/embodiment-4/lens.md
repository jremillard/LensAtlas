# Zoom lens, embodiment 4

- lens: US5900991A/embodiment-4
- source: US5900991A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.109 to 67.053
- f_number: 4.12 to 9.5
- half_field_deg: 35.93 to 17.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact wide-angle zoom lens
system". It has 6 elements and 2 aspheric surfaces. The focal length is 29.109 to 67.053 mm at
f/4.12 to 9.5, with a half field of 35.93 to 17.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 29.109 | 4.12 | 35.93 | 7.834 | 10.224 |
| 2 | 67.053 | 9.5 | 17.9 | 1.6 | 46.028 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.293 | 2 | 1.835 / 42.98 | element 1 |
| 2 | -109.343 | 0.5 | air | asphere |
| 3 | 16.653 | 3.1 | 1.744 / 44.9 | element 2 |
| 4 | 12.008 | 2.87 | 1.48749 / 70.44 | element 3 |
| 5 | -14.731 | 0.1 | air |  |
| 6 | 44.158 | 1.72 | 1.497 / 81.61 | element 4 |
| 7 | -17.63 | 1 | air | stop |
| 8 | infinity | d8 | air |  |
| 9 | -37.453 | 1.68 | 1.80518 / 25.46 | element 5, asphere |
| 10 | -19.879 | 3.81 | air |  |
| 11 | -8.422 | 1.2 | 1.8042 / 46.5 | element 6 |
| 12 | -61.869 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 500 | 1.852574894242E-04 | 5.823707995541E-07 | 1.30352822457E-07 |
| 9 | -10.6335459281 | 4.900859303605E-05 | 4.603361132574E-07 | 8.68890449841E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.109 | mm | 0.116 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.224 | mm | 0.174654 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 67.053 | mm | 0.268 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.028 | mm | 0.402318 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
