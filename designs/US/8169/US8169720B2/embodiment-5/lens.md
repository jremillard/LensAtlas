# Wide-angle lens with rear focus, 5 elements, 14.21 mm, f/2.8

- lens: US8169720B2/embodiment-5
- source: US8169720B2
- example: Embodiment 5, table 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14.21 to 14.12
- f_number: 2.8 to 2.9
- half_field_deg: 37.4 to 36.6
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
| 1 | 14.21 | infinity | 2.8 | 37.4 | 5 | 21.62 |
| 2 | 14.12 | 99.92 | 2.9 | 36.6 | 4.315 | 23.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.037 | 1.8 | 1.68965 / 52.9 | element 1, asphere |
| 2 | 10.366 | 16.339 | air | asphere |
| 3 | 26.582 | 3.434 | 1.88300 / 40.8 | element 2 |
| 4 | -213.405 | 9.361 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -15.396 | 1.5 | 1.71736 / 29.5 | element 3 |
| 7 | 28.284 | 3.4 | 1.72916 / 54.7 | element 4 |
| 8 | -28.284 | 0.1 | air |  |
| 9 | 30.297 | 5 | 1.49700 / 81.6 | element 5, asphere |
| 10 | -15.371 | 0 | air | asphere |
| 11 | infinity | 2.45 | 1.51633 / 64.1 | cover glass |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.107E-05 | -1.744E-07 | 4.806E-10 | -3.894E-13 |
| 2 | -0.356 | 5.54E-06 | -1.066E-07 | -2.619E-09 | 0 |
| 9 | 0 | -5.265E-05 | 1.66E-07 | -1.253E-10 | -1.523E-11 |
| 10 | 0.704 | 7.38E-05 | 1.867E-07 | 1.317E-09 | -3.892E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.21 | mm | 0.0568 | printed | lens table of Embodiment 5, table 5 in text.md |
| f_2 | focal length | position 2 | 14.12 | mm | 0.0565 | printed | lens table of Embodiment 5, table 5 in text.md |
| m | magnification | position 2 | -0.129 |  | 0.002 | printed | table 5 of text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 21.62 | mm | 0.03 | printed | table 5 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance of position 2 is calculated so that the printed magnification follows. It
  comes out as 99.9 mm; the patent prints 0.1 m.
- A8 of surface 2 is printed as -0.2619E-09. With it the blur over the field is 0.16 mm RMS. With
  -0.2619E-08 it is 0.002 mm, so that is used. No other single change of an aspheric term comes
  near.
- The table was read by an AI from the text of the patent and traced before it was taken.
