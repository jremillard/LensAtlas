# Wide-angle projection lens with even light, 31.8 mm, F/2

- lens: US5200861A/table-9
- source: US5200861A
- example: Table 9, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.8
- f_number: 2.0
- half_field_deg: 34.2
- magnification: -0.02857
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

- Object at a distance of 1104.977 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.3688 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 19.2931 | 3.17 | air | asphere |
| 3 | infinity | 3.219 | air | stop |
| 4 | -19.2931 | 7 | 1.49354 / 57.34 | asphere |
| 5 | -22.3688 | 4.2083 | air | asphere |
| 6 | -30.6876 | 2 | 1.73432 / 28.11 |  |
| 7 | 41.8645 | 16 | 1.59142 / 61.03 |  |
| 8 | -22.491 | 0.2 | air |  |
| 9 | 43.4151 | 15 | 1.49354 / 57.34 | asphere |
| 10 | -54.7325 | 36.3263 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.5049E-05 | -6.0329E-07 | 7.1036E-09 | 7.394E-11 | -1.4417E-12 | 7.115E-15 |
| 2 | 0 | 1.1952E-04 | 6.5573E-07 | -2.3267E-08 | 1.5254E-09 | -3.1105E-11 | 2.5483E-13 |
| 4 | 0 | -1.1952E-04 | -6.5573E-07 | 2.3267E-08 | -1.5254E-09 | 3.1105E-11 | -2.5483E-13 |
| 5 | 0 | -9.5049E-05 | 6.0329E-07 | -7.1036E-09 | -7.394E-11 | 1.4417E-12 | -7.115E-15 |
| 9 | 0 | -8.2733E-06 | 2.0516E-09 | 1.3076E-11 | -3.2641E-14 | 2.7708E-17 | -5.6395E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.8 | mm | 0.0636 | printed | Table 16 |
| magnification | magnification |  | -0.02857 |  | 0.000114 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 10.17 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
