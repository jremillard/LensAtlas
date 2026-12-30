# Zoom lens, 12 elements, 8.13 to 80 mm, f/2

- lens: US5966245A/embodiment-2
- source: US5966245A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.13 to 80
- f_number: 2
- half_field_deg: 28.45 to 2.75
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
2 aspheric surfaces. The focal length is 8.13 to 80 mm at f/2, with a half field of 28.45 to 2.75
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), by its numbers; the patent does not say so in the
  table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.13 | 2 | 28.45 | 1.5 | 55.052 | 2.707 | 0.1 | 3.658422 |
| 2 | 25 | 2 | 8.9 | 33.071 | 23.48 | 1.397 | 1.416 | 3.649934 |
| 3 | 80 | 2 | 2.75 | 54.549 | 2 | 1.977 | 0.844 | 3.647469 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.2065 | 1.8 | 1.85504 / 23.78 | element 1 |
| 2 | 59.7838 | 5.8 | 1.57098 / 71.3 | element 2 |
| 3 | -550.259 | 0.1 | air |  |
| 4 | 56.109 | 3.8 | 1.4572 / 90.31 | element 3 |
| 5 | 155.1498 | d5 | air |  |
| 6 | 819.7789 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 22.0124 | 6.3499 | air |  |
| 8 | -29.6409 | 1 | 1.69979 / 55.53 | element 5 |
| 9 | 29.6976 | 0.2 | air |  |
| 10 | 29.0354 | 2 | 1.84281 / 21 | element 6 |
| 11 | 146.007 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 33.5424 | 6.9327 | 1.57098 / 71.3 | element 7, asphere |
| 14 | -14.238 | 1 | 1.76651 / 40.1 | element 8 |
| 15 | -43.0482 | d15 | air |  |
| 16 | 31.0185 | 5.17 | 1.57098 / 71.3 | element 9 |
| 17 | -45.9716 | 0.1 | air |  |
| 18 | 15.5957 | 1 | 1.88814 / 40.78 | element 10 |
| 19 | 10.1763 | 4.5724 | 1.6052 / 65.48 | element 11 |
| 20 | -18506 | d20 | air |  |
| 21 | 10.7535 | 1.2335 | 1.88814 / 40.78 | element 12, asphere |
| 22 | 6.3488 | 7.3568 | air |  |
| 23 | infinity | 5 | 1.51825 / 64.15 | filter |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.8676E-05 | 1.6576E-08 | -4.0075E-11 |
| 21 | 0 | 1.4712E-05 | 1.6441E-07 | -1.9954E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.13 | mm | 0.0325 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 21 is printed as 0.14712 x 10^-14 and taken as 0.14712 x 10^-4
  (embodiment 1 has 0.26769 x 10^-4). The light is then sharp within 0.01 mm; as printed it misses
  by 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
