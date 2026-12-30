# Wide camera lens, 13 elements, 24.52 mm, f/1.44

- lens: US9297986B2/embodiment-4
- source: US9297986B2
- example: Embodiment 4, Tables 13 to 16, in text.md
- type: camera lens, prime
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.521 to None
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | D1 | D2 | D3 |
|---|---|---|---|---|---|---|---|
| 1 | infinity | 24.521 | 1.44 | 30.7 | 2 | 9.036 | 19.165 |
| 2 | 70 | not given | not given | not given | 6.307 | 4.729 | 19.185 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.624 | 2 | 1.65682 / 55.2 | element 1 |
| 2 | 24.213 | 6.259 | air |  |
| 3 | 37.398 | 8.809 | 1.84700 / 23.8 | element 2 |
| 4 | -487.325 | 3.646 | air |  |
| 5 | -821.231 | 1.5 | 1.79055 / 31.6 | element 3 |
| 6 | 17.404 | 18.62 | air |  |
| 7 | 204.75 | 6.135 | 1.79012 / 47.1 | element 4 |
| 8 | -27.302 | 0.1 | air |  |
| 9 | -46.309 | 1.5 | 1.84700 / 23.8 | element 5 |
| 10 | -81.619 | 0.1 | air |  |
| 11 | 30.495 | 8.358 | 1.62314 / 58.4 | element 6, asphere |
| 12 | -24.391 | 1.7 | 1.90000 / 22.5 | element 7 |
| 13 | -48.099 | 1 | air |  |
| 14 | infinity | D1 | air | stop |
| 15 | -128.51 | 1 | 1.87031 / 33.1 | element 8 |
| 16 | 11.243 | 4.324 | 1.90000 / 22.5 | element 9 |
| 17 | 21.362 | D2 | air |  |
| 18 | -45.246 | 3.607 | 1.77272 / 53.4 | element 10 |
| 19 | -17.199 | 1 | 1.81257 / 24.8 | element 11 |
| 20 | -26.012 | 0.786 | air |  |
| 21 | 47.411 | 5.401 | 1.83294 / 43.4 | element 12, asphere |
| 22 | -48.202 | 1.054 | air |  |
| 23 | -62.902 | 1.4 | 1.71018 / 28.9 | element 13 |
| 24 | -1072.646 | D3 | air |  |
| 25 | infinity | 2.8 | 1.51680 / 64.2 | filter |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 11 | -1 | -2.70034E-07 |
| 21 | -1 | 6.06841E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.521 | mm | 0.0981 | printed | lens table of Embodiment 4, Tables 13 to 16 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.5 | mm | 0.002 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.5 | mm | 0.002 | printed | last thickness, Table 15 |
| m_2 | magnification | position 2 | -0.2702 |  | 0.001 | printed | Table 15 in text.md: MAG |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
