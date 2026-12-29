# Wide-angle projection lens with even light, 35.1 mm, F/2.5

- lens: US5200861A/table-11
- source: US5200861A
- example: Table 11, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 35.1
- f_number: 2.5
- half_field_deg: 34.5
- magnification: -0.03985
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

- Object at a distance of 868.0783 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.6797 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 12.7917 | 6.48 | air | asphere |
| 3 | infinity | 3.5079 | air | stop |
| 4 | -12.7917 | 7 | 1.49354 / 57.34 | asphere |
| 5 | -19.6797 | 0.5 | air | asphere |
| 6 | -140.8208 | 6 | 1.74795 / 44.50 |  |
| 7 | -30.3776 | 10.2111 | air |  |
| 8 | -353.9825 | 2 | 1.81265 / 25.24 |  |
| 9 | 34.1227 | 19 | 1.51872 / 63.98 |  |
| 10 | -44.2173 | 0.2 | air |  |
| 11 | 52.4065 | 14 | 1.49354 / 57.34 | asphere |
| 12 | -75.7172 | 37.032 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.6425E-05 | 1.1426E-07 | -3.4005E-09 | 9.5787E-11 | -8.2815E-13 | 2.809E-15 |
| 2 | 0 | 4.5128E-05 | 2.2813E-07 | -3.6849E-08 | 1.098E-10 | 9.6187E-12 | -7.574E-14 |
| 4 | 0 | -4.5128E-05 | -2.2913E-07 | 3.6849E-08 | -1.098E-10 | -9.6187E-12 | 7.754E-14 |
| 5 | 0 | -4.6425E-05 | -1.1426E-07 | 3.4005E-09 | -9.5787E-11 | 8.2815E-13 | -2.809E-15 |
| 11 | 0 | -4.7487E-06 | 4.276E-09 | -5.3235E-13 | -1.1185E-14 | 1.9094E-17 | -9.65E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.1 | mm | 0.0702 | printed | Table 16 |
| magnification | magnification |  | -0.03985 |  | 0.000159 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 13.48 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
