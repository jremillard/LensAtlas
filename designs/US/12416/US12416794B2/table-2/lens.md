# Close-up lens, 15 elements, 92.7001 mm, f/2.1549

- lens: US12416794B2/table-2
- source: US12416794B2
- example: Example 2, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 92.7001
- f_number: 2.1549
- half_field_deg: 12.5935
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up lens by Tamron from a patent on lenses that focus from infinity to life size and closer.
It has 15 elements and one aspheric surface. For a far object it has 92.7001 mm at f/2.1549 and a
half field of 12.5935 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.633.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 92.7001 | infinity | 2.1549 | 12.5935 | 3.4132 | 31.4879 | 2.2 | 12.7918 |
| 2 | 61.6892 | 230.977 | 3.2 | not given | 20.3409 | 14.5603 | 6.4277 | 8.5641 |
| 3 | 46.478 | 160.177 | 3.8 | not given | 20.3409 | 3.4745 | 17.5134 | 8.5641 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.6607 | 3.3383 | 1.76169 / 50.13 | element 1 |
| 2 | -288.1781 | 0.6336 | air |  |
| 3 | 79.9614 | 5.124 | 1.497 / 81.61 | element 2 |
| 4 | -257.8755 | 0.2 | air |  |
| 5 | 74.5842 | 5.5062 | 1.59282 / 68.62 | element 3 |
| 6 | -132.5628 | 1 | 1.84666 / 23.78 | element 4 |
| 7 | 243.9703 | d7 | air |  |
| 8 | -133.7219 | 0.8 | 1.76665 / 49.89 | element 5 |
| 9 | 102.8476 | 0.5442 | air |  |
| 10 | 133.0884 | 4.4475 | 1.92286 / 20.88 | element 6 |
| 11 | -83.2619 | 0.8 | 1.80817 / 44.37 | element 7 |
| 12 | 49.2117 | d12 | air |  |
| 13 | infinity | 1 | air |  |
| 14 | 32.0346 | 1 | 1.81052 / 24.88 | element 8 |
| 15 | 21.5241 | 10.3613 | 1.51502 / 76.75 | element 9 |
| 16 | -146.3724 | 0.4168 | air |  |
| 17 | 84.896 | 3.7046 | 1.57154 / 66.04 | element 10, asphere |
| 18 | -186.2521 | d18 | air |  |
| 19 | 106.0691 | 6.4737 | 1.767 / 26.49 | element 11 |
| 20 | -24.4352 | 0.8 | 1.84872 / 33.72 | element 12 |
| 21 | 28.982 | d21 | air |  |
| 22 | 51.8305 | 5.5661 | 1.86838 / 38.28 | element 13 |
| 23 | -47.7138 | 1.5121 | air |  |
| 24 | -76.4518 | 1.3 | 1.51214 / 58.15 | element 14 |
| 25 | 53.2939 | 12.9816 | air |  |
| 26 | -25.4575 | 1 | 1.84666 / 23.78 | element 15 |
| 27 | -58.6778 | 15 | air |  |
| 28 | infinity | 2.5 | 1.51633 / 64.14 | cover glass |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|
| 17 | 0 | 1.51299E-09 | 9.60398E-12 | -2.04325E-14 | 8.36539E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.7001 | mm | 0.371 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 61.6892 | mm | 0.247 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 46.478 | mm | 0.186 | printed | lens table of Example 2 in text.md |
| m_2 | magnification | position 2 | -0.5 |  | 0.004 | printed | table 2 in text.md |
| m_3 | magnification | position 3 | -0.8 |  | 0.004 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is the printed imaging distance (object to image) minus the printed total
  length TL.
- The focal length changes because groups move when the lens is focused.
- The table was read by an AI from the text of the patent and traced before it was taken.
