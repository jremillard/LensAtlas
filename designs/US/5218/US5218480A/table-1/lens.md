# Wide-angle projection lens with a long back distance, 108.6 mm, F/3.68

- lens: US5218480A/table-1
- source: US5218480A
- example: Table 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 108.6
- f_number: 3.68
- half_field_deg: 37.0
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

- Object at a distance of 1242.039 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.0349 | 5 | 1.49378 / 56.95 | asphere |
| 2 | 34.6801 | 16.7055 | air |  |
| 3 | 65.9226 | 15.3782 | 1.62408 / 36.05 |  |
| 4 | -162.4377 | 3 | 1.74435 / 52.43 |  |
| 5 | 47.3852 | 2.9332 | air |  |
| 6 | 38.7648 | 11 | 1.49378 / 56.95 | asphere |
| 7 | 108.0509 | 19.2033 | air |  |
| 8 | -135.8052 | 12 | 1.65222 / 33.60 |  |
| 9 | -22.9143 | 2 | 1.81080 / 40.40 |  |
| 10 | -85.7226 | 1 | air |  |
| 11 | infinity | 21.8029 | air | stop |
| 12 | -124.4576 | 9 | 1.51872 / 64.02 |  |
| 13 | -54.4326 | 4 | 1.81264 / 25.27 |  |
| 14 | -491.9398 | 1.7144 | air |  |
| 15 | -214.1831 | 10.0152 | 1.49378 / 56.95 |  |
| 16 | -63.8143 | 0.2 | air | asphere |
| 17 | -1344.129 | 23.0473 | 1.59142 / 61.03 |  |
| 18 | -60.7625 | 250 | air |  |
| 19 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 20 | infinity | 0.0087 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4966E-06 | -1.2247E-10 | -3.4536E-14 | 1.6546E-16 | -8.7797E-20 | 1.8616E-23 |
| 6 | 0 | -7.5901E-09 | -6.1143E-10 | 6.028E-12 | 3.9748E-16 | -1.112E-17 | 1.3167E-20 |
| 16 | 0 | 5.4967E-07 | 1.6532E-10 | 1.3261E-13 | -1.9777E-17 | 8.8289E-21 | -2.2085E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.6 | mm | 0.2172 | printed | Table 9 |
| magnification | magnification |  | -0.08604 |  | 0.000344 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 1 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
