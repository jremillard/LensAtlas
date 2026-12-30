# Wide-angle lens with rear focus, 5 elements, 17.41 mm, f/2

- lens: US8169720B2/embodiment-3
- source: US8169720B2
- example: Embodiment 3, table 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 17.41 to 16.85
- f_number: 2 to 2.1
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for cameras by Hoya (Pentax) from the patent "Rear focus wide-angle lens system
and electronic imaging device using the same". It has 5 elements. For close focus the lenses behind
the stop move forward.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d5 | d12 |
|---|---|---|---|---|---|---|
| 1 | 17.41 | infinity | 2 | 31.9 | 5 | 22.49 |
| 2 | 16.85 | 100.08 | 2.1 | 31.9 | 2.07 | 25.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.471 | 1.8 | 1.80466 / 40.7 | element 1, asphere |
| 2 | 12.459 | 11.144 | air | asphere |
| 3 | 24.73 | 5.8 | 1.88300 / 40.8 | element 2 |
| 4 | -99.212 | 10.614 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -11.347 | 1.5 | 1.71736 / 29.5 | element 3 |
| 7 | 45.785 | 4.3 | 1.72916 / 54.7 | element 4 |
| 8 | -15.749 | 0.1 | air |  |
| 9 | 37.314 | 4.8 | 1.49700 / 81.6 | element 5, asphere |
| 10 | -22.05 | 0 | air | asphere |
| 11 | infinity | 2.45 | 1.51633 / 64.1 | cover glass |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.803E-05 | -2.121E-07 | 5.315E-10 |
| 2 | 0 | 9.743E-07 | -1.965E-07 | -2.527E-09 |
| 9 | 0 | -2.318E-05 | 1.332E-08 | 0 |
| 10 | 0 | 2.632E-05 | -2.122E-08 | 1.55E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.41 | mm | 0.0696 | printed | lens table of Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 16.85 | mm | 0.0674 | printed | lens table of Embodiment 3, table 3 in text.md |
| m | magnification | position 2 | -0.157 |  | 0.002 | printed | table 3 of text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 22.49 | mm | 0.03 | printed | table 3 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of position 2 is calculated so that the printed magnification follows. It
  comes out as 100.1 mm; the patent prints 0.1 m.
- At f/2 and the edge of the field the outer rays go wide. They are probably cut off in the real
  lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
