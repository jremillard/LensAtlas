# Wide camera lens, 11 elements, 24.61 mm, f/1.44

- lens: US9297986B2/embodiment-5
- source: US9297986B2
- example: Embodiment 5, Tables 17 to 20, in text.md
- type: camera lens, prime
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.612 to None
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

| position | object distance | focal length | F-number | half field (deg) | D1 | D2 |
|---|---|---|---|---|---|---|
| 1 | infinity | 24.612 | 1.44 | 30.6 | 2.03 | 8.568 |
| 2 | 70 | not given | not given | not given | 6.57 | 4.027 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.906 | 2 | 1.62299 / 61.1 | element 1 |
| 2 | 31.872 | 4.823 | air |  |
| 3 | 46.112 | 8.262 | 1.84666 / 24.9 | element 2 |
| 4 | 533.307 | 10.343 | air |  |
| 5 | 249.778 | 1.6 | 1.73077 / 42.5 | element 3 |
| 6 | 17.895 | 23.335 | air |  |
| 7 | 54.271 | 8.511 | 1.60602 / 60.4 | element 4, asphere |
| 8 | -29.515 | 0.1 | air |  |
| 9 | 33.455 | 7.482 | 1.59282 / 72.1 | element 5 |
| 10 | -32.253 | 1.6 | 1.92286 / 21.8 | element 6 |
| 11 | -114.663 | 1.012 | air |  |
| 12 | infinity | D1 | air | stop |
| 13 | -229.438 | 1.2 | 1.59551 / 41.1 | element 7, asphere |
| 14 | 19.424 | D2 | air |  |
| 15 | 127.907 | 4 | 1.91082 / 37.0 | element 8 |
| 16 | -26.31 | 1 | 1.56732 / 44.9 | element 9 |
| 17 | 109.873 | 0.786 | air |  |
| 18 | -1196.642 | 3.757 | 1.80470 / 43.0 | element 10, asphere |
| 19 | -29.572 | 0.765 | air |  |
| 20 | -52.097 | 1.4 | 1.58144 / 42.9 | element 11 |
| 21 | 6204.991 | 19.723 | air |  |
| 22 | infinity | 2 | 1.51680 / 67.5 | filter |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -5.35397E-06 | 0 |
| 13 | -1 | -4.1712E-06 | 0 |
| 18 | -1 | -9.43807E-06 | 2.07285E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.612 | mm | 0.0984 | printed | lens table of Embodiment 5, Tables 17 to 20 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.5 | mm | 0.002 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.5 | mm | 0.0031 | printed | last thickness, Table 19 |
| m_2 | magnification | position 2 | -0.24348 |  | 0.001 | printed | Table 19 in text.md: MAG |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
