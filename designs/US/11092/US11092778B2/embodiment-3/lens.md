# Fast portrait lens, 14 elements, 131 mm, f/1.41

- lens: US11092778B2/embodiment-3
- source: US11092778B2
- example: Numerical embodiment 3, table 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 131.0
- f_number: 1.41
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens by Canon for portraits with a full-frame camera. A lens member in the middle, with
the stop, moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number 1.41 (focal length divided by entrance pupil diameter).
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.73 | 19.68 | 1.59282 / 68.6 |  |
| 2 | -282.917 | 3.8 | 1.80610 / 33.3 |  |
| 3 | 291.338 | 28.21 | air |  |
| 4 | 94.864 | 4.99 | 1.92286 / 18.9 |  |
| 5 | 172.469 | 0.18 | air |  |
| 6 | 48.867 | 14.4 | 1.49700 / 81.5 |  |
| 7 | 260.068 | 8.36 | air |  |
| 8 | 106.172 | 3 | 1.85478 / 24.8 | asphere |
| 9 | 33.463 | 19.71 | air |  |
| 10 | infinity | 3.95 | air | stop |
| 11 | -177.17 | 2 | 1.69895 / 30.1 |  |
| 12 | 32.258 | 11.56 | 1.72916 / 54.7 |  |
| 13 | -79.189 | 1.9 | air |  |
| 14 | -53.982 | 2 | 1.71700 / 47.9 |  |
| 15 | 52.584 | 1 | 1.60401 / 20.8 |  |
| 16 | 67.339 | 8.13 | 1.91082 / 35.3 |  |
| 17 | -65.641 | 7.3 | air |  |
| 18 | 13043.336 | 8.21 | 1.6968 / 55.5 |  |
| 19 | -43.123 | 2.3 | 1.48749 / 70.2 |  |
| 20 | 157.62 | 6.8 | air |  |
| 21 | -47.693 | 2.5 | 1.48749 / 70.2 |  |
| 22 | 38.707 | 8.63 | 1.64000 / 60.1 |  |
| 23 | -250.661 | 13.66 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.0341E-06 | -1.0439E-11 | 3.6372E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131 | mm | 0.524 | printed | Numerical embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
