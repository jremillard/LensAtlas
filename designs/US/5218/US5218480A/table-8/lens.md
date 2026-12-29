# Wide-angle projection lens with a long back distance, 41.21 mm, F/2.87

- lens: US5218480A/table-8
- source: US5218480A
- example: Table 8, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.21
- f_number: 2.87
- half_field_deg: 41.7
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

- Object at a distance of 820.8337 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.1619 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 46.6574 | 24.3937 | air |  |
| 3 | 158.9949 | 6 | 1.64128 / 55.19 |  |
| 4 | 53.0765 | 78.0459 | air |  |
| 5 | -155.905 | 2.2182 | 1.83930 / 37.05 |  |
| 6 | 22.2678 | 12 | 1.81264 / 25.27 |  |
| 7 | -219.54 | 17.12 | air |  |
| 8 | infinity | 6.745 | air | stop |
| 9 | -260.1993 | 11 | 1.51872 / 64.02 |  |
| 10 | -33.9132 | 2.6619 | 1.81264 / 25.27 |  |
| 11 | 372.8117 | 0.2 | air |  |
| 12 | 110.0612 | 12 | 1.49354 / 57.34 |  |
| 13 | -89.6261 | 2.8 | air | asphere |
| 14 | -80.3868 | 10 | 1.51872 / 64.02 |  |
| 15 | -52.1945 | 0 | air |  |
| 16 | -257.6454 | 17 | 1.51872 / 64.02 |  |
| 17 | -50.7737 | 170.0131 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.8361E-08 | 6.287E-10 | -2.7386E-13 | 5.031E-17 | 7.3191E-23 | -9.1572E-26 |
| 13 | 0 | 3.1608E-06 | -1.8013E-09 | 7.1687E-12 | -1.0824E-14 | 7.7148E-18 | -2.1739E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.21 | mm | 0.08242 | printed | Table 9 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 17.12 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
