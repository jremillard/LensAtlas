# Wide-angle projection lens with even light, 49.2 mm, F/3

- lens: US5200861A/table-2
- source: US5200861A
- example: Table 2, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.2
- f_number: 3.0
- half_field_deg: 40.8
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

- Object at a distance of 1037.051 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7823 | 8 | 1.49354 / 57.34 | asphere |
| 2 | 15.3391 | 8.5 | air | asphere |
| 3 | infinity | 8.2622 | air | stop |
| 4 | -19.2783 | 8 | 1.49354 / 57.34 | asphere |
| 5 | -22.0151 | 0.7006 | air | asphere |
| 6 | -278.3887 | 12 | 1.79014 / 43.71 |  |
| 7 | -36.102 | 5.678 | air |  |
| 8 | -219.4608 | 3 | 1.81264 / 25.27 |  |
| 9 | 41.9952 | 32.8145 | 1.59142 / 61.03 |  |
| 10 | -70.2855 | 37.5903 | air |  |
| 11 | 48.8208 | 16.815 | 1.49354 / 57.34 | asphere |
| 12 | 145.94 | 21.3026 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.1438E-06 | 6.6971E-08 | 6.6016E-10 | 4.6032E-12 | -1.49E-14 | 1.88E-17 |
| 2 | 0 | 2.4632E-06 | 3.4507E-07 | -2.4588E-09 | 3.0071E-12 | 8.6228E-14 | -3.6929E-16 |
| 4 | 0 | -2.5177E-05 | -1.8804E-07 | 2.9206E-10 | -6.4143E-13 | -3.6155E-14 | 1.0792E-16 |
| 5 | 0 | -1.1031E-05 | -6.7063E-08 | 5.4704E-10 | 4.6228E-12 | 1.6128E-14 | -2.5696E-17 |
| 11 | 0 | -1.0937E-06 | -8.8407E-10 | 3.7569E-13 | 2.5503E-16 | -4.8636E-20 | -5.8071E-24 |
| 12 | 0 | 1.4726E-06 | -2.1298E-09 | 5.1792E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.2 | mm | 0.0984 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 16.5 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
