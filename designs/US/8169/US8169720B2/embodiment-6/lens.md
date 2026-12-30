# Wide-angle lens with rear focus, 6 elements, 14.23 mm, f/2.8

- lens: US8169720B2/embodiment-6
- source: US8169720B2
- example: Embodiment 6, table 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14.23 to 13.85
- f_number: 2.8 to 2.9
- half_field_deg: 37.3 to 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for cameras by Hoya (Pentax) from the patent "Rear focus wide-angle lens system
and electronic imaging device using the same". It has 6 elements. For close focus the lenses behind
the stop move forward.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d14 |
|---|---|---|---|---|---|---|
| 1 | 14.23 | infinity | 2.8 | 37.3 | 5.001 | 19.47 |
| 2 | 13.85 | 100.15 | 2.9 | 37.5 | 2.992 | 21.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.092 | 2 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 13.545 | 3.669 | air | asphere |
| 3 | 32.942 | 1.5 | 1.65295 / 36.8 | element 2, asphere |
| 4 | 14.729 | 8.2 | air |  |
| 5 | 22.038 | 5.7 | 1.88300 / 40.8 | element 3 |
| 6 | -65.192 | 6.381 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.029 | 1.5 | 1.71736 / 29.5 | element 4 |
| 9 | 19.822 | 3.859 | 1.72916 / 54.7 | element 5 |
| 10 | -30.703 | 0.1 | air |  |
| 11 | 33.251 | 5.17 | 1.49700 / 81.6 | element 6, asphere |
| 12 | -13.952 | 0 | air | asphere |
| 13 | infinity | 2.45 | 1.51633 / 64.1 | cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.668E-05 | -9.182E-08 | 3.717E-10 |
| 2 | 0 | -4.595E-05 | -1.589E-07 | -9.646E-11 |
| 3 | 0 | -6.507E-05 | 0 | 0 |
| 11 | 0 | -7.38E-05 | -1.45E-08 | 0 |
| 12 | 0 | 5.82E-05 | -6.426E-08 | 4.789E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.23 | mm | 0.0569 | printed | lens table of Embodiment 6, table 6 in text.md |
| f_2 | focal length | position 2 | 13.85 | mm | 0.0554 | printed | lens table of Embodiment 6, table 6 in text.md |
| m | magnification | position 2 | -0.128 |  | 0.002 | printed | table 6 of text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 19.47 | mm | 0.03 | printed | table 6 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of position 2 is calculated so that the printed magnification follows. It
  comes out as 100.1 mm; the patent prints 0.1 m.
- The table was read by an AI from the text of the patent and traced before it was taken.
