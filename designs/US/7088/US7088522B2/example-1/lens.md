# Zoom lens, 11 elements, 6.18 to 71.6 mm, f/2.88 to 3.72

- lens: US7088522B2/example-1
- source: US7088522B2
- example: Numerical example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 71.6
- f_number: 2.88 to 3.72
- half_field_deg: 29.9 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 11 elements and 1
aspheric surface. The focal length is 6.18 to 71.6 mm at f/2.88 to 3.72, with a half field of 29.9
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
| 1 | 6.18 | 2.88 | 29.9 | 0.8 | 26.12 | 9.2 | 4.75 | 2.3 | 8.429284 |
| 2 | 33.44 | not given | not given | 24.62 | 7.57 | 1.849 | 4.27 | 7.06 | 8.425931 |
| 3 | 71.6 | 3.72 | 2.8 | 32.13 | 2.33 | 1.402 | 10.19 | 0.73 | 8.425984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.271 | 1.4 | 1.84666 / 23.9 | element 1 |
| 2 | 35.239 | 4.15 | 1.496999 / 81.5 | element 2 |
| 3 | -727.318 | 0.2 | air |  |
| 4 | 32.37 | 2.96 | 1.772499 / 49.6 | element 3 |
| 5 | 87.455 | d5 | air |  |
| 6 | 41.747 | 0.9 | 1.834 / 37.2 | element 4 |
| 7 | 8.157 | 4.28 | air |  |
| 8 | -31.353 | 0.65 | 1.603112 / 60.6 | element 5 |
| 9 | 20.99 | 0.8 | air |  |
| 10 | 15.447 | 2 | 1.92286 / 18.9 | element 6 |
| 11 | 40.804 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.31 | 2.7 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -113.723 | 2.3 | air |  |
| 15 | 13.851 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 8.337 | 0.8 | air |  |
| 17 | 30.907 | 1.6 | 1.48749 / 70.2 | element 9 |
| 18 | 87.748 | 1.16 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 21.29 | 2.4 | 1.696797 / 55.5 | element 10 |
| 21 | -17.369 | 0.6 | 1.84666 / 23.9 | element 11 |
| 22 | -53.522 | d22 | air |  |
| 23 | infinity | 2.2 | 1.51633 / 64.1 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0.0461172 | -9.39953E-05 | 3.98419E-05 | -9.24552E-05 | 2.7847E-05 | -3.75811E-06 | 9.7451E-08 | 2.20007E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Numerical example 1 in text.md |
| f_2 | focal length | position 2 | 33.44 | mm | 0.134 | printed | Numerical example 1 in text.md |
| f_3 | focal length | position 3 | 71.6 | mm | 0.286 | printed | Numerical example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the space D12 behind the stop only once, 9.2. It fits the shortest focal length
  only. The text says that the stop moves by itself during zooming, so this space varies; its values
  for the other two positions, 1.849 and 1.402, are calculated here from the printed focal lengths.
  With them the image stays in place within 0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
