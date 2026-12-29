# Wide-angle projection lens with even light, 49.3 mm, F/3

- lens: US5200861A/table-15
- source: US5200861A
- example: Table 15, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.3
- f_number: 3.0
- half_field_deg: 35.4
- magnification: -0.04673
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle lens by U.S. Precision Lens, from the patent "Lens systems". It copies a picture, for
example of a small liquid crystal display, on a large screen, or the other way round. Two bent
lenses with their hollow sides towards each other stand on both sides of the stop, and stronger
lenses follow. On the short side all beams come in straight (telecentric), as such displays need it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1020.049 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.2062 | 5.5 | 1.49378 / 56.95 | asphere |
| 2 | 20.3715 | 25.63 | air | asphere |
| 3 | infinity | 31.4413 | air | stop |
| 4 | -17.0763 | 5.5 | 1.49378 / 56.95 | asphere |
| 5 | -19.1565 | 13.2978 | air | asphere |
| 6 | 147.0498 | 25 | 1.83930 / 37.05 | asphere |
| 7 | -68.6781 | 66.1807 | air |  |
| 8 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 9 | infinity | -0.0535 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.9714E-06 | 1.2362E-07 | -1.3554E-09 | 5.6254E-12 | -1.024E-14 | 7.0558E-18 |
| 2 | 0 | 4.5123E-06 | 2.083E-07 | -4.5701E-09 | 3.0666E-11 | -8.7266E-14 | 9.2155E-17 |
| 4 | 0 | 9.7013E-06 | -4.1735E-07 | 4.7807E-09 | -3.1622E-11 | 1.0137E-13 | -1.3253E-16 |
| 5 | 0 | -3.0672E-06 | -1.2914E-07 | 1.37E-09 | -7.6464E-12 | 1.9872E-14 | -2.1095E-17 |
| 6 | 0 | -3.1484E-06 | 3.3506E-09 | -2.8481E-12 | 1.4208E-15 | -3.5832E-19 | 3.1941E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.3 | mm | 0.0986 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 31.13 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
