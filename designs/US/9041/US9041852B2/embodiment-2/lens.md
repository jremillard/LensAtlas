# Camera lens with two focusing modes, 25 to 21.8 mm, f/2.86

- lens: US9041852B2/embodiment-2
- source: US9041852B2
- example: Embodiment 2, Tables 10 and 11, in text.md
- type: camera lens, prime
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 25 to 21.81
- f_number: 2.86 to 2.53
- half_field_deg: 23.205 to 21.16
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus in two groups for the same double focusing: the group behind the stop
focuses quickly, and the whole lens moves out for near objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d12 | d14 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 25 | 2.86 | 23.205 | 0.1 | 13.05 | 9.63 |
| 2 | 94.8475 | 21.81 | 2.53 | 23.53 | 4.68 | 8.47 | 9.63 |
| 3 | 107.2538 | 25 | 2.86 | 21.025 | 0.1 | 13.05 | 15.52 |
| 4 | 43.6408 | 21.81 | 2.53 | 21.16 | 4.68 | 8.47 | 15.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.357 | 3.1 | 1.88300 / 40.76 | element 1 |
| 2 | 56.116 | 0.1 | air |  |
| 3 | 14.804 | 0.95 | 1.71300 / 53.87 | element 2 |
| 4 | 7.197 | 7.87 | air |  |
| 5 | infinity | 0.45 | air |  |
| 6 | infinity | 1.15 | air | stop |
| 7 | infinity | 3.99 | air |  |
| 8 | -16.892 | 0.83 | 1.69895 / 30.13 | element 3 |
| 9 | 19.669 | 3.86 | 1.77250 / 49.60 | element 4 |
| 10 | -23.985 | 0.1 | air |  |
| 11 | 33.83 | 4.2 | 1.58313 / 59.38 | element 5, asphere |
| 12 | -12.588 | d12 | air | asphere |
| 13 | 36.891 | 2 | 1.51633 / 64.14 | element 6 |
| 14 | 14.627 | d14 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 2.21 | 1.51633 / 64.14 | filter |
| 17 | infinity | 3.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | 0 | -4.49818E-05 | 1.02178E-09 |
| 12 | -0.935 | 2.10096E-05 | -1.60991E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | lens table of Embodiment 2, Tables 10 and 11 in text.md |
| f_2 | focal length | position 2 | 21.81 | mm | 0.0872 | printed | lens table of Embodiment 2, Tables 10 and 11 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | lens table of Embodiment 2, Tables 10 and 11 in text.md |
| f_4 | focal length | position 4 | 21.81 | mm | 0.0872 | printed | lens table of Embodiment 2, Tables 10 and 11 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 3.42 | mm | 0.0137 | printed | the last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 3.42 | mm | 0.0137 | printed | the last thickness |
| im_3 | paraxial image distance from the last surface | position 3 | 3.42 | mm | 0.0137 | printed | the last thickness |
| im_4 | paraxial image distance from the last surface | position 4 | 3.42 | mm | 0.0137 | printed | the last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are worked out: printed distance from the object to the image minus the
  length of the lens. Position 1 is infinity in the first mode, 2 a near object in the first mode, 3
  and 4 are the far and near ends of the second mode.
- The table was read by an AI from the text of the patent and traced before it was taken.
