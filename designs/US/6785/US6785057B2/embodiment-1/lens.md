# Zoom lens, 6 elements, 5.2 to 14.4 mm, f/2.9 to 5

- lens: US6785057B2/embodiment-1
- source: US6785057B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 14.4
- f_number: 2.9 to 5
- half_field_deg: 29.8 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 5.2 to 14.4 mm at f/2.9 to 5, with a half
field of 29.8 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.9 | 29.8 | 13.11 | 4.82 | 0.8751171 |
| 2 | 8.63 | not given | not given | 6.44 | 8.52 | 0.8801994 |
| 3 | 14.4 | 5 | 11.2 | 2.39 | 14.74 | 0.8933076 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.1184 | 1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 4.1 | 1.4 | air | asphere |
| 3 | 7.0428 | 2.19 | 1.84666 / 23.8 | element 2 |
| 4 | 19.3593 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.437 | 2.99 | 1.7725 / 49.6 | element 3 |
| 7 | -5.437 | 0.56 | 1.72151 / 29.2 | element 4 |
| 8 | 9.8887 | 0.45 | air |  |
| 9 | 5.7325 | 1 | 1.50869 / 56 | element 5, asphere |
| 10 | 5.3643 | d10 | air | asphere |
| 11 | 20.8289 | 1.7 | 1.50869 / 56 | element 6 |
| 12 | -18.5391 | 2.98 | air |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.282695 | -2.826525E-04 | 1.971951E-05 | -5.887686E-07 | 7.72451E-09 |
| 2 | -1.78009 | 1.803997E-03 | -4.271172E-06 | 6.618535E-07 | -1.738877E-08 |
| 9 | 1.510877 | -1.615613E-03 | -3.162416E-04 | -3.309882E-05 | -1.462002E-07 |
| 10 | -3.834706 | 6.604927E-03 | -2.519868E-04 | -2.436108E-05 | -1.082942E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.0208 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.63 | mm | 0.0345 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The K of the patent is 1 for a sphere (its equation has 1 - K C² Y²): only with this reading does
  the light focus at full aperture. The table here gives K - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
