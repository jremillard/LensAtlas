# Zoom lens, 8 elements, 39 to 193.47 mm, f/5 to 13

- lens: US6657792B2/embodiment-6
- source: US6657792B2
- example: Embodiment 6 (table 6) in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 193.47
- f_number: 5 to 13
- half_field_deg: 28.5 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 193.47 mm at f/5 to 13, with a half field of 28.5 to
6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.5 | 2.5 | 5 | 14.75 | 10.11 |
| 2 | 110.21 | 8.2 | 10.9 | 14.48 | 2.13 | 6.37 | 45.6 |
| 3 | 193.47 | 13 | 6.3 | 17.45 | 1.5 | 3.3 | 88.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.273 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -66.961 | 0.1 | air |  |
| 3 | 29.3 | 3 | 1.618 / 63.4 | element 2 |
| 4 | -156.873 | d4 | air |  |
| 5 | -28.092 | 2.6 | 1.883 / 40.8 | element 3 |
| 6 | 12.945 | 2.3 | 1.84666 / 23.8 | element 4 |
| 7 | 80.376 | d7 | air |  |
| 8 | 17.411 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 10.438 | 6 | 1.6968 / 55.5 | element 6 |
| 10 | -28.163 | 1.11 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -148.286 | 2.9 | 1.74077 / 27.8 | element 7, asphere |
| 13 | -35.297 | 3.35 | air | asphere |
| 14 | -11.311 | 1.5 | 1.72916 / 54.7 | element 8 |
| 15 | 226.231 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 4.4473E-05 | -9.3328E-08 | 0 |
| 12 | 0 | 1.7693E-05 | -2.4582E-07 | 3.4384E-09 |
| 13 | 0 | -4.3961E-05 | -1.4116E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 6 (table 6) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.11 | mm | 0.15 | printed | Embodiment 6 (table 6) in text.md |
| f_2 | focal length | position 2 | 110.21 | mm | 0.441 | printed | Embodiment 6 (table 6) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.6 | mm | 0.15 | printed | Embodiment 6 (table 6) in text.md |
| f_3 | focal length | position 3 | 193.47 | mm | 0.774 | printed | Embodiment 6 (table 6) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 88.61 | mm | 0.15 | printed | Embodiment 6 (table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 28.163 for the radius of surface 10. The minus sign is lost: with -28.163 all
  three focal lengths and image distances agree with the printed ones.
- The text puts the diaphragm 1.11 mm behind surface 10. It has its own row here, surface 11, so the
  later surfaces have one number more than in the patent. The printed space d10 (15.86, 7.48, 4.41)
  is split there.
- The table was read by an AI from the text of the patent and traced before it was taken.
