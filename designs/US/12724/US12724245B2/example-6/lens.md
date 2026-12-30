# Telephoto lens, 18 elements, 390.03 to 275.02 mm, f/2.91 to 3.08

- lens: US12724245B2/example-6
- source: US12724245B2
- example: Example 6, in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 390.03 to 275.02
- f_number: 2.91 to 3.08
- half_field_deg: 3.21 to 4.52
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from a patent on lenses with thin resin layers. It has 18 elements and 3
aspheric surfaces. The focal length is 390.03 to 275.02 mm at f/2.91 to 3.08, with a half field of
3.21 to 4.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d12 | d14 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 390.03 | 2.91 | 3.21 | infinity | 10.0796 | 32.823 | 0.2 | 16.211 |
| 2 | 375.86 | 2.93 | 3.32 | 20000 | 11.852 | 31.0506 | 0.6879 | 15.7232 |
| 3 | 275.02 | 3.08 | 4.52 | 2000 | 28.2638 | 14.6391 | 5.6778 | 10.7332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 344.3393 | 9.85 | 1.65844 / 50.88 | element 1 |
| 2 | 9919.9769 | 0.2 | air |  |
| 3 | 181.3545 | 0.2 | 1.5145 / 51.97 | resin, asphere |
| 4 | 185.949 | 9.1 | 1.497 / 81.54 | element 2 |
| 5 | 358.1698 | 125.14 | air |  |
| 6 | 140.6255 | 5.25 | 1.94595 / 17.98 | element 3 |
| 7 | 344.6495 | 1 | air |  |
| 8 | 65.04 | 12.6 | 1.43384 / 95.16 | element 4 |
| 9 | 5892.6284 | 0.15 | air |  |
| 10 | 477.7687 | 1.85 | 1.85478 / 24.8 | element 5 |
| 11 | 43.8041 | 13.6 | 1.43875 / 94.66 | element 6 |
| 12 | 1194.8566 | d12 | air |  |
| 13 | 158.5665 | 1.35 | 1.85478 / 24.8 | element 7 |
| 14 | 58.4684 | d14 | air |  |
| 15 | infinity | 1 | air |  |
| 16 | 115.2657 | 1.2 | 1.6968 / 55.53 | element 8 |
| 17 | 43.3861 | 6 | 1.43875 / 94.66 | element 9 |
| 18 | -248.0207 | 1 | air |  |
| 19 | infinity | 3.27 | air |  |
| 20 | 107.396 | 1.2 | 1.7725 / 49.6 | element 10 |
| 21 | 45.1591 | 0.15 | 1.5145 / 51.97 | resin |
| 22 | 43.9923 | 3.25 | air | asphere |
| 23 | -141.6322 | 1.2 | 1.58913 / 61.13 | element 11 |
| 24 | 52.9991 | 3.5 | 1.85478 / 24.8 | element 12 |
| 25 | 120.0135 | 1.27 | air |  |
| 26 | 65.3167 | 12 | 1.76182 / 26.52 | element 13 |
| 27 | -63.2044 | d27 | air |  |
| 28 | infinity | 1.68 | air |  |
| 29 | -64.1888 | 0.15 | 1.5145 / 51.97 | resin, asphere |
| 30 | -61.3546 | 1 | 1.804 / 46.58 | element 14 |
| 31 | 442.1135 | d31 | air |  |
| 32 | 150.2757 | 8.7 | 1.66565 / 35.63 | element 15 |
| 33 | -38.4438 | 1.4 | 1.43875 / 94.66 | element 16 |
| 34 | 35.3372 | 0.86 | air |  |
| 35 | 35.4743 | 11 | 1.66565 / 35.63 | element 17 |
| 36 | -55.7379 | 1.4 | 1.94595 / 17.98 | element 18 |
| 37 | 123.2032 | 46.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.20055E-08 | -6.85436E-13 | 3.59105E-19 | -3.89407E-21 | 0 |
| 22 | 0 | -5.82385E-08 | -3.14565E-10 | -6.48513E-13 | 1.00609E-15 | 0 |
| 29 | 0 | -4.67182E-07 | -1.68166E-09 | 9.63799E-12 | -3.54032E-14 | 4.56322E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 390.03 | mm | 1.56 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 375.86 | mm | 1.5 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 275.02 | mm | 1.1 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table prints 46.0663 mm as the last space. The light comes together at the printed back
  focus of 46.20 mm, and the printed overall length also needs that value. It is used here.
- The positions are the settings for a far object and two near ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
