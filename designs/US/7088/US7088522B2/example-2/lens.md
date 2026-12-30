# Zoom lens, 11 elements, 6.18 to 71.6 mm, f/2.89 to 3.72

- lens: US7088522B2/example-2
- source: US7088522B2
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 71.6
- f_number: 2.89 to 3.72
- half_field_deg: 29.9 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and 1
aspheric surface. The focal length is 6.18 to 71.6 mm at f/2.89 to 3.72, with a half field of 29.9
to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.89 | 29.9 | 0.8 | 25.7 | 8.2 | 5.04 | 2.3 | 8.817276 |
| 2 | 33 | not given | not given | 24.57 | 7.32 | 1.638 | 4.08 | 7.53 | 8.820402 |
| 3 | 71.6 | 3.72 | 2.8 | 32.4 | 2.14 | 1.395 | 9.86 | 1.35 | 8.808353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.7 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 33.739 | 4.2 | 1.48749 / 70.2 | element 2 |
| 3 | -898.423 | 0.2 | air |  |
| 4 | 32.45 | 3 | 1.772499 / 49.6 | element 3 |
| 5 | 99.562 | d5 | air |  |
| 6 | 36.566 | 0.9 | 1.834 / 37.2 | element 4 |
| 7 | 7.869 | 4.26 | air |  |
| 8 | -27.388 | 0.65 | 1.603112 / 60.6 | element 5 |
| 9 | 21.339 | 0.8 | air |  |
| 10 | 15.41 | 2 | 1.92286 / 18.9 | element 6 |
| 11 | 41.628 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.35 | 2.7 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -145.235 | 2.3 | air |  |
| 15 | 13.635 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.331 | 0.8 | air |  |
| 17 | 34.335 | 1.6 | 1.48749 / 70.2 | element 9 |
| 18 | 127.356 | 1.16 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 22.014 | 2.4 | 1.696797 / 55.5 | element 10 |
| 21 | -15.869 | 0.6 | 1.84666 / 23.9 | element 11 |
| 22 | -44.811 | d22 | air |  |
| 23 | infinity | 2.2 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.118699 | -9.45131E-05 | 3.73897E-05 | -9.38973E-05 | 2.82019E-05 | -3.80754E-06 | 9.92306E-08 | 2.14516E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 33 | mm | 0.132 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 71.6 | mm | 0.286 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the space D12 behind the stop only once, 8.2. It fits the shortest focal length
  only. The text says that the stop moves by itself during zooming, so this space varies; its values
  for the other two positions, 1.638 and 1.395, are calculated here from the printed focal lengths.
  With them the image stays in place within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
