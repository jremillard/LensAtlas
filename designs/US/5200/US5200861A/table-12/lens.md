# Wide-angle projection lens with even light, 48 mm, F/3

- lens: US5200861A/table-12
- source: US5200861A
- example: Table 12, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.0
- f_number: 3.0
- half_field_deg: 41.5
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

- Object at a distance of 1004.384 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.551 | 5.5 | 1.49354 / 57.34 | asphere |
| 2 | 17.4872 | 19.9 | air | asphere |
| 3 | infinity | 15.8001 | air | stop |
| 4 | -23.4278 | 5.5 | 1.49354 / 57.34 | asphere |
| 5 | -34.1799 | 0.2 | air | asphere |
| 6 | -3692.633 | 14 | 1.59142 / 61.04 |  |
| 7 | -45.1257 | 21.4848 | air |  |
| 8 | 120.8268 | 28 | 1.59142 / 61.04 |  |
| 9 | -51.8789 | 3.5 | 1.81265 / 25.24 |  |
| 10 | 1243.322 | 0.2 | air |  |
| 11 | 85.8452 | 8 | 1.49354 / 57.34 | asphere |
| 12 | 994.1133 | 0.2 | air | asphere |
| 13 | 91.167 | 19 | 1.59142 / 61.04 |  |
| 14 | -700 | 47.4133 | air |  |
| 15 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 16 | infinity | -0.2186 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.4634E-06 | 4.7695E-08 | 4.6866E-10 | 2.1849E-12 | -4.465E-15 | 3.4118E-18 |
| 2 | 0 | 1.5629E-05 | -1.294E-07 | -2.754E-10 | 1.0827E-11 | -5.2229E-14 | 7.3752E-17 |
| 4 | 0 | -8.9157E-06 | -3.2675E-09 | -4.327E-10 | 2.5434E-12 | -7.4108E-15 | 5.7722E-18 |
| 5 | 0 | -1.3761E-05 | 3.2223E-08 | -2.8187E-10 | -8.8409E-13 | -1.424E-15 | 6.8811E-19 |
| 11 | 0 | -1.9635E-06 | 4.7273E-10 | 1.91325E-13 | -3.7657E-16 | 2.0398E-19 | -3.8569E-23 |
| 12 | 0 | 8.551E-07 | 8.6817E-11 | -5.9245E-15 | 2.541E-18 | -9.5451E-22 | -1.3381E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48 | mm | 0.096 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 25.4 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
