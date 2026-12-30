# Wide camera lens, 12 elements, 24.52 mm, f/1.44

- lens: US9297986B2/embodiment-3
- source: US9297986B2
- example: Embodiment 3, Tables 9 to 12, in text.md
- type: camera lens, prime
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.523 to None
- f_number: 1.44 to None
- half_field_deg: 30.7 to None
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
| 1 | infinity | 24.523 | 1.44 | 30.7 | 2.574 | 12.326 | 19.176 |
| 2 | 70 | not given | not given | not given | 10.157 | 4.742 | 19.183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.333 | 2 | 1.64769 / 35.5 | element 1 |
| 2 | 27.909 | 5.628 | air |  |
| 3 | 42.434 | 8.852 | 1.84666 / 24.9 | element 2 |
| 4 | -701.831 | 2.502 | air |  |
| 5 | 334.98 | 1.6 | 1.60562 / 45.9 | element 3 |
| 6 | 16.749 | 23.071 | air |  |
| 7 | 56.14 | 7.94 | 1.48463 / 73.5 | element 4, asphere |
| 8 | -25.056 | 0.1 | air |  |
| 9 | 65.44 | 5.64 | 1.80420 / 48.8 | element 5 |
| 10 | -35.241 | 1.6 | 1.92286 / 21.8 | element 6 |
| 11 | -248.309 | 1.389 | air |  |
| 12 | infinity | D1 | air | stop |
| 13 | -72.852 | 1.1 | 1.53172 / 51.3 | element 7 |
| 14 | 16.935 | 2.314 | 1.92286 / 21.8 | element 8 |
| 15 | 20.253 | D2 | air |  |
| 16 | -96.819 | 4 | 1.80420 / 48.8 | element 9 |
| 17 | -19.298 | 1 | 1.80518 / 26.6 | element 10 |
| 18 | -41.687 | 0.786 | air |  |
| 19 | 55.157 | 5.29 | 1.83481 / 44.8 | element 11 |
| 20 | -38.92 | 1.069 | air |  |
| 21 | -35.622 | 1.4 | 1.68893 / 32.6 | element 12 |
| 22 | -181.378 | D3 | air |  |
| 23 | infinity | 2.8 | 1.51680 / 67.5 | filter |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | -1 | -8.12036E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.523 | mm | 0.0981 | printed | lens table of Embodiment 3, Tables 9 to 12 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.5 | mm | 0.002 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.5 | mm | 0.002 | printed | last thickness, Table 11 |
| m_2 | magnification | position 2 | -0.2731 |  | 0.001 | printed | Table 11 in text.md: MAG |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
