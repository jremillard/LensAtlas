# Wide camera lens, 11 elements, 24.62 mm, f/1.44

- lens: US9297986B2/embodiment-2
- source: US9297986B2
- example: Embodiment 2, Tables 5 to 8, in text.md
- type: camera lens, prime
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.617 to None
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
| 1 | infinity | 24.617 | 1.44 | 30.6 | 2.303 | 8.697 | 19.182 |
| 2 | 70 | not given | not given | not given | 6.852 | 4.148 | 19.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.886 | 2 | 1.69680 / 58.3 | element 1 |
| 2 | 32.93 | 4.604 | air |  |
| 3 | 43.554 | 10.084 | 1.84666 / 24.9 | element 2 |
| 4 | 806.677 | 8.768 | air |  |
| 5 | 523.269 | 1.6 | 1.74950 / 36.7 | element 3 |
| 6 | 18.41 | 22.989 | air |  |
| 7 | 56.729 | 9.5 | 1.60602 / 60.4 | element 4, asphere |
| 8 | -29.717 | 0.1 | air |  |
| 9 | 32.77 | 7.468 | 1.59240 / 71.8 | element 5 |
| 10 | -34.308 | 1.6 | 1.92286 / 21.8 | element 6 |
| 11 | -119.502 | 1.027 | air |  |
| 12 | infinity | D1 | air | stop |
| 13 | -104.307 | 1.2 | 1.54814 / 48.1 | element 7 |
| 14 | 19.138 | D2 | air |  |
| 15 | 129.488 | 4 | 1.91082 / 37.0 | element 8 |
| 16 | -26.739 | 1 | 1.59551 / 41.1 | element 9 |
| 17 | -289.187 | 0.786 | air |  |
| 18 | -145.047 | 3.335 | 1.80470 / 42.9 | element 10, asphere |
| 19 | -30.395 | 1.115 | air |  |
| 20 | -59.932 | 1.4 | 1.76182 / 27.9 | element 11 |
| 21 | -502.406 | D3 | air |  |
| 22 | infinity | 2.8 | 1.51680 / 67.5 | filter |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -1 | -5.56187E-06 | 0 |
| 18 | -1 | -1.00959E-05 | 1.90096E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.617 | mm | 0.0985 | printed | lens table of Embodiment 2, Tables 5 to 8 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.5 | mm | 0.002 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 0.5 | mm | 0.002 | printed | last thickness, Table 7 |
| m_2 | magnification | position 2 | -0.2459 |  | 0.001 | printed | Table 7 in text.md: MAG |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 24,617 and read as 24.617.
- The table was read by an AI from the text of the patent and traced before it was taken.
