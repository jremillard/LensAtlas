# Zoom lens, 13 elements, 38.9904 to 154.0058 mm, f/4.05 to 11

- lens: US5781348A/embodiment-1
- source: US5781348A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9904 to 154.0058
- f_number: 4.05 to 11
- half_field_deg: 29.43 to 6.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 38.9904 to 154.0058 mm at f/4.05 to 11, with a half field of
29.43 to 6.54 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.9904 | 4.05 | 29.43 | 2.1456 | 4.4282 | 3.1446 | 16.8858 | 9.1062 |
| 2 | 75.3947 | 6.38 | 15.43 | 12.6142 | 2.4447 | 5.1281 | 8.985 | 30.8789 |
| 3 | 154.0058 | 11 | 6.54 | 25.1214 | 1.2621 | 6.3107 | 1.8869 | 70.4949 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.7417 | 4.039 | 1.48749 / 70.45 | element 1 |
| 2 | -41.5811 | 1.388 | 1.86074 / 23.01 | element 2 |
| 3 | -63.8257 | d3 | air |  |
| 4 | -41.0313 | 1.136 | 1.79668 / 45.37 | element 3 |
| 5 | 21.9975 | 0.884 | air |  |
| 6 | 18.896 | 3.155 | 1.78472 / 25.8 | element 4 |
| 7 | -125.8654 | 1.01 | air |  |
| 8 | -21.0597 | 1.136 | 1.79668 / 45.37 | element 5 |
| 9 | -222.7733 | d9 | air |  |
| 10 | 440.0524 | 2.146 | 1.5168 / 64.1 | element 6 |
| 11 | -20.2051 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | -44.701 | 1.262 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -65.6383 | 0.379 | air |  |
| 15 | 27.9565 | 3.408 | 1.48749 / 70.45 | element 8 |
| 16 | -15.0304 | 1.262 | 1.86074 / 23.01 | element 9 |
| 17 | -24.8801 | 2.019 | air |  |
| 18 | -26.1571 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -21.9891 | d19 | air |  |
| 20 | -63.2306 | 3.155 | 1.80458 / 25.5 | element 11 |
| 21 | -22.5326 | 0.252 | air |  |
| 22 | -53.6801 | 1.262 | 1.79668 / 45.37 | element 12 |
| 23 | -215.3584 | 4.291 | air |  |
| 24 | -15.1445 | 1.515 | 1.77279 / 49.45 | element 13 |
| 25 | -832.1512 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.11756E-05 | -5.3809E-08 | -1.35276E-09 | 9.4562E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9904 | mm | 0.156 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1062 | mm | 0.2339424 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 75.3947 | mm | 0.302 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.8789 | mm | 0.4523682 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 154.0058 | mm | 0.616 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.4949 | mm | 0.9240348 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints the index 1.79968 for surface 4. With 1.79668, the glass of surfaces 8
  and 22 with the same Abbe number 45.37, the three focal lengths and image distances come out as
  printed (within 0.02 %); as printed they are 1 to 3 % off.
- The heading of the table prints 184.29 mm for the longest focal length, copied from example 4; the
  table of spaces prints 154.0058, and the lens gives that.
- The table was read by an AI from the text of the patent and traced before it was taken.
