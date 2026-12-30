# Wide-angle projection lens with even light, 35 mm, F/2

- lens: US5200861A/table-4
- source: US5200861A
- example: Table 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 35.0
- f_number: 2.0
- half_field_deg: 34.3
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

- Object at a distance of 864.5035 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.6738 | 6 | 1.49354 / 57.34 | asphere |
| 2 | 14.4544 | 7.61 | air | asphere |
| 3 | infinity | 3.8714 | air | stop |
| 4 | -14.4544 | 6 | 1.49354 / 57.34 | asphere |
| 5 | -22.6738 | 0.5 | air | asphere |
| 6 | -43.2373 | 5 | 1.74795 / 44.50 |  |
| 7 | -30.2256 | 0.2 | air |  |
| 8 | infinity | 6 | 1.74795 / 44.50 |  |
| 9 | -51.6464 | 10.5351 | air |  |
| 10 | -575.6311 | 2 | 1.81265 / 25.24 |  |
| 11 | 32.7772 | 23.5201 | 1.51872 / 63.98 |  |
| 12 | -41.7643 | 0.2 | air |  |
| 13 | 43.4795 | 13.5 | 1.49354 / 57.34 | asphere |
| 14 | 4001.641 | 28.166 | air | asphere |
| 15 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 16 | infinity | 0.0144 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.9155E-05 | 2.2463E-07 | -5.7949E-09 | 9.9282E-11 | -6.8862E-13 | 1.9504E-15 |
| 2 | 0 | 6.5098E-05 | 5.6798E-07 | 4.46E-09 | -1.3934E-10 | 1.6961E-12 | 1.6243E-15 |
| 4 | 0 | -6.5098E-05 | -5.6798E-07 | -4.46E-09 | 1.3934E-10 | -1.6961E-12 | -1.6243E-15 |
| 5 | 0 | -4.9155E-05 | -2.2463E-07 | 5.7949E-09 | -9.9282E-11 | 6.8862E-13 | -1.9504E-15 |
| 13 | 0 | -2.3027E-06 | -1.5752E-09 | -6.6567E-13 | -9.0928E-15 | 1.7995E-17 | -5.3345E-21 |
| 14 | 0 | 1.8696E-06 | -5.2905E-09 | -4.4993E-13 | 4.0746E-16 | 1.896E-18 | 3.867E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.07 | printed | Table 16 |
| magnification | magnification |  | -0.03985 |  | 0.000159 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 13.61 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected misprint:** the aspheric term A14 of surface 5 is -1.9504E-15, not 1.9504E-15; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 30, 36, 97, 756 micrometers (rms radius); with the printed value they are 5076,
  2983, 3191, 1806. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value. The lens is built like a mirror image around
  its middle, and in the printed table only this term breaks the symmetry.
