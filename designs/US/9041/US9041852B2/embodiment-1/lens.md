# Camera lens with two focusing modes, 25 mm, f/2.86

- lens: US9041852B2/embodiment-1
- source: US9041852B2
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: camera lens, prime
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 24.91 to 25.53
- f_number: 2.86 to 2.59
- half_field_deg: 25.1 to 20.68
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus in three groups. The middle group focuses quickly over a short range. For
near objects the other groups move apart, and the middle group focuses again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d4 | d8 | d9 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 24.91 | 2.86 | 25.1 | 3.75 | 1 | 0 | 9.63 |
| 2 | 201.8398 | 25.29 | 2.63 | 22.42 | 1 | 3.75 | 0 | 9.63 |
| 3 | 213.9508 | 25.14 | 2.82 | 23.175 | 3.75 | 1 | 0.5 | 12 |
| 4 | 109.1504 | 25.53 | 2.59 | 20.68 | 1 | 3.75 | 0.5 | 12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.416 | 1 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 27.152 | 0.9 | air | asphere |
| 3 | 59.029 | 2.61 | 1.88300 / 40.76 | element 2 |
| 4 | -22.026 | d4 | air |  |
| 5 | -83.975 | 1 | 1.84666 / 23.78 | element 3 |
| 6 | 79.45 | 0.2 | air |  |
| 7 | 18.492 | 2.23 | 1.88300 / 40.76 | element 4 |
| 8 | -589.84 | d8 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 1036.21 | 1 | 1.72825 / 28.46 | element 5 |
| 12 | 14.719 | 3.59 | air |  |
| 13 | -13.597 | 1 | 1.84666 / 23.78 | element 6 |
| 14 | 149.004 | 3.37 | 1.81600 / 46.62 | element 7 |
| 15 | -14.745 | 0.3 | air |  |
| 16 | 63.836 | 2.78 | 1.90366 / 31.32 | element 8 |
| 17 | -38.092 | 9.23 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | infinity | 4.08 | 1.51633 / 64.14 | filter |
| 20 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.656 | -3.45569E-05 | -1.81632E-07 | 1.42064E-11 |
| 2 | -10.037 | 8.25272E-05 | -5.69998E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.91 | mm | 0.0996 | printed | lens table of Embodiment 1, Tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 25.29 | mm | 0.101 | printed | lens table of Embodiment 1, Tables 1 and 2 in text.md |
| f_3 | focal length | position 3 | 25.14 | mm | 0.101 | printed | lens table of Embodiment 1, Tables 1 and 2 in text.md |
| f_4 | focal length | position 4 | 25.53 | mm | 0.102 | printed | lens table of Embodiment 1, Tables 1 and 2 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 1.3 | mm | 0.01 | printed | the last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 1.3 | mm | 0.015 | printed | the last thickness |
| im_3 | paraxial image distance from the last surface | position 3 | 1.3 | mm | 0.015 | printed | the last thickness |
| im_4 | paraxial image distance from the last surface | position 4 | 1.3 | mm | 0.02 | printed | the last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are worked out: printed distance from the object to the image minus the
  length of the lens. Position 1 is infinity in the first mode, 2 a near object in the first mode, 3
  and 4 are the far and near ends of the second mode.
- Tables 4 to 9 have nine more settings of the same lens, not taken over.
- The table was read by an AI from the text of the patent and traced before it was taken.
