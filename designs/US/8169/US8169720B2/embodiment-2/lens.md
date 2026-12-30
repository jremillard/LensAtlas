# Wide-angle lens with rear focus, 5 elements, 17.8 mm, f/2.8

- lens: US8169720B2/embodiment-2
- source: US8169720B2
- example: Embodiment 2, table 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 17.8 to 17.22
- f_number: 2.8 to 2.9
- half_field_deg: 31.2 to 31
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
| 1 | 17.8 | infinity | 2.8 | 31.2 | 4.999 | 22.91 |
| 2 | 17.22 | 99.71 | 2.9 | 31 | 1.914 | 25.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.227 | 1.8 | 1.80466 / 40.7 | element 1, asphere |
| 2 | 11.186 | 7.394 | air | asphere |
| 3 | 22.1 | 5.7 | 1.88300 / 40.8 | element 2 |
| 4 | -66.502 | 8.991 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -10.451 | 1.5 | 1.71736 / 29.5 | element 3 |
| 7 | 74.162 | 3.6 | 1.72916 / 54.7 | element 4 |
| 8 | -15.646 | 0.1 | air |  |
| 9 | 53.258 | 4.3 | 1.49700 / 81.6 | element 5, asphere |
| 10 | -15.544 | 0 | air | asphere |
| 11 | infinity | 2.45 | 1.51633 / 64.1 | cover glass |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.773E-05 | -3.44E-07 | 1.196E-09 |
| 2 | 0 | -1.006E-05 | -5.587E-07 | -3.946E-09 |
| 9 | 0 | -3.905E-05 | 6.491E-08 | 0 |
| 10 | 0 | 3.419E-05 | 2.932E-08 | 5.83E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.8 | mm | 0.0712 | printed | lens table of Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 17.22 | mm | 0.0689 | printed | lens table of Embodiment 2, table 2 in text.md |
| m | magnification | position 2 | -0.165 |  | 0.002 | printed | table 2 of text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 22.91 | mm | 0.03 | printed | table 2 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of position 2 is calculated so that the printed magnification follows. It
  comes out as 99.7 mm; the patent prints 0.1 m.
- The table was read by an AI from the text of the patent and traced before it was taken.
