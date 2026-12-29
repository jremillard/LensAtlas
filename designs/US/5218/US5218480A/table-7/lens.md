# Wide-angle projection lens with a long back distance, 40.51 mm, F/2.87

- lens: US5218480A/table-7
- source: US5218480A
- example: Table 7, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.51
- f_number: 2.87
- half_field_deg: 42.0
- magnification: -0.04673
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

- Object at a distance of 811.3307 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -562.9973 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 69.7026 | 29.2336 | air |  |
| 3 | -171.8047 | 6 | 1.49354 / 57.34 |  |
| 4 | -472.6218 | 51.1723 | air | asphere |
| 5 | -179.9509 | 2.5 | 1.81080 / 40.40 |  |
| 6 | 19.7244 | 15 | 1.81264 / 25.27 |  |
| 7 | 202.51 | 1 | air |  |
| 8 | 92.9324 | 9 | 1.57829 / 41.25 |  |
| 9 | -28.801 | 2 | 1.81080 / 40.40 |  |
| 10 | -3595.395 | 22.8 | air |  |
| 11 | infinity | 2.6503 | air | stop |
| 12 | 241.4227 | 15 | 1.51872 / 64.02 |  |
| 13 | -41.4693 | 3.5 | 1.81264 / 25.27 |  |
| 14 | -1732.975 | 4.015 | air |  |
| 15 | -118 | 7 | 1.49354 / 57.34 |  |
| 16 | -74.5824 | 0.2 | air | asphere |
| 17 | 2060.494 | 18.954 | 1.51872 / 64.02 |  |
| 18 | -63.8123 | 0 | air |  |
| 19 | -215.5601 | 18.1276 | 1.51872 / 64.02 |  |
| 20 | -62.7541 | 170 | air |  |
| 21 | infinity | 3.5 | 1.51872 / 64.02 |  |
| 22 | infinity | 0.0012 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4354E-06 | -7.9148E-11 | -1.3743E-13 | 8.2937E-17 | -1.9166E-20 | 1.7419E-24 |
| 4 | 0 | 1.3853E-06 | -3.2699E-10 | 3.1083E-14 | 9.6594E-18 | -3.4114E-21 | -1.2423E-24 |
| 16 | 0 | 1.5628E-06 | 4.6105E-10 | 2.8789E-13 | -2.2082E-16 | 3.7941E-20 | -6.5996E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.51 | mm | 0.08102 | printed | Table 9 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 15: the patent prints the radius -75.5824. With it the focal length is 40.89 mm and that
  of the second group 77.04 mm. With -74.5824 they are 40.51 and 76.65 mm as in Table 9. So one
  digit is wrong in the print, and -74.5824 is used here.
- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 22.8 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
