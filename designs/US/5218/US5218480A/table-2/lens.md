# Wide-angle projection lens with a long back distance, 108.24 mm, F/3.68

- lens: US5218480A/table-2
- source: US5218480A
- example: Table 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 108.24
- f_number: 3.68
- half_field_deg: 36.3
- magnification: -0.08604
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle projection lens by U.S. Precision Lens, from the patent "Retrofocus wide angle lens".
It throws the pictures of liquid crystal panels on a large screen. The long distance to the panels
leaves room for the mirrors that join the three colors. The first group spreads the light, the
second one collects it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1241.61 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.6598 | 5 | 1.49378 / 56.95 | asphere |
| 2 | 32.9936 | 20.2616 | air |  |
| 3 | 431.1641 | 15 | 1.62408 / 36.05 |  |
| 4 | -64.833 | 3 | 1.74435 / 52.43 |  |
| 5 | 886.8083 | 15.701 | air |  |
| 6 | 333.5692 | 3 | 1.83930 / 37.05 |  |
| 7 | 26.6827 | 14 | 1.67765 / 31.94 |  |
| 8 | -156.6556 | 1.1643 | air |  |
| 9 | -115.3066 | 4 | 1.49354 / 57.34 |  |
| 10 | -126.3225 | 1.87 | air | asphere |
| 11 | infinity | 25.0638 | air | stop |
| 12 | -629.796 | 12 | 1.51872 / 64.02 |  |
| 13 | -61.1854 | 4 | 1.74706 / 27.56 |  |
| 14 | infinity | 3.7387 | air |  |
| 15 | -191.831 | 10 | 1.49378 / 56.95 |  |
| 16 | -68.286 | 0.2 | air | asphere |
| 17 | -188.4562 | 20 | 1.51872 / 64.02 |  |
| 18 | -54.0627 | 250.0632 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.1495E-06 | 8.0396E-11 | 1.5864E-13 | 6.6273E-17 | -9.4058E-20 | 5.0338E-23 |
| 10 | 0 | -8.0611E-07 | -2.2254E-09 | -1.2837E-12 | 3.539E-15 | 7.9124E-18 | -3.2865E-20 |
| 16 | 0 | 5.8121E-07 | 2.1925E-10 | -2.1401E-15 | -3.6387E-17 | 3.7385E-20 | -1.0942E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.24 | mm | 0.21648 | printed | Table 9 |
| magnification | magnification |  | -0.08604 |  | 0.000344 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 1.87 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
