# Wide camera lens, 11 elements, 24.62 mm, f/1.44

- lens: US9297986B2/embodiment-1
- source: US9297986B2
- example: Embodiment 1, Tables 1 to 4, in text.md
- type: camera lens, prime
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.624 to None
- f_number: 1.44 to None
- half_field_deg: 30.6 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A fast wide camera lens by Samsung. Behind the stop only one thin group moves to focus, which keeps
the motor small and quick.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | D1 | D2 | D3 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 24.624 | 1.44 | 30.6 | 2.282 | 8.52 | 19.704 |
| 2 | 70.218 | not given | not given | not given | 6.831 | 3.971 | 19.712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.415 | 2 | 1.66449 / 59.4 | element 1 |
| 2 | 32.371 | 4.837 | air |  |
| 3 | 47.368 | 8.251 | 1.84666 / 24.9 | element 2 |
| 4 | 715.88 | 10.346 | air |  |
| 5 | 265.82 | 1.6 | 1.72973 / 39.9 | element 3 |
| 6 | 18.189 | 22.598 | air |  |
| 7 | 52.023 | 9.306 | 1.60602 / 60.4 | element 4, asphere |
| 8 | -29.73 | 0.1 | air |  |
| 9 | 34.28 | 7.205 | 1.59282 / 72.1 | element 5 |
| 10 | -34.37 | 1.6 | 1.92286 / 21.8 | element 6 |
| 11 | -118.494 | 1.034 | air |  |
| 12 | infinity | D1 | air | stop |
| 13 | -105.576 | 1.2 | 1.55740 / 46.0 | element 7 |
| 14 | 19 | D2 | air |  |
| 15 | 97.418 | 4 | 1.91000 / 39.7 | element 8 |
| 16 | -27.715 | 1 | 1.58739 / 40.6 | element 9 |
| 17 | 145.198 | 0.786 | air |  |
| 18 | -294.421 | 3.448 | 1.80470 / 42.9 | element 10, asphere |
| 19 | -31.677 | 1.091 | air |  |
| 20 | -58.249 | 1.4 | 1.61011 / 39.0 | element 11 |
| 21 | -234.115 | D3 | air |  |
| 22 | infinity | 2 | 1.51680 / 67.5 | filter |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -5.87431E-06 | 0 |
| 18 | -1 | -8.36614E-06 | 1.96736E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.624 | mm | 0.0985 | printed | lens table of Embodiment 1, Tables 1 to 4 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.5 | mm | 0.002 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.5 | mm | 0.002 | printed | last thickness, Table 3 |
| m_2 | magnification | position 2 | -0.2453 |  | 0.001 | printed | Table 3 in text.md: MAG |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
