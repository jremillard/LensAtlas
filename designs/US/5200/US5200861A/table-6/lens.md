# Wide-angle projection lens with even light, 49.1 mm, F/3

- lens: US5200861A/table-6
- source: US5200861A
- example: Table 6, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.1
- f_number: 3.0
- half_field_deg: 40.9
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

- Object at a distance of 1030.987 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.7376 | 5.5 | 1.49378 / 56.95 | asphere |
| 2 | 16.4354 | 14.46 | air | asphere |
| 3 | infinity | 8.676 | air | stop |
| 4 | -16.4354 | 5.5 | 1.49378 / 56.95 | asphere |
| 5 | -23.7376 | 0.7 | air | asphere |
| 6 | 149.1692 | 9.8 | 1.81080 / 40.40 |  |
| 7 | -58.3276 | 10.2857 | air |  |
| 8 | -94.3722 | 2.8 | 1.81264 / 25.27 |  |
| 9 | 47.5779 | 27.9659 | 1.51872 / 64.02 |  |
| 10 | -68.9731 | 0.28 | air |  |
| 11 | 103.6153 | 15 | 1.64128 / 55.19 |  |
| 12 | -1178.895 | 0.28 | air |  |
| 13 | 67.1063 | 16 | 1.49378 / 56.95 | asphere |
| 14 | infinity | 44.2202 | air |  |
| 15 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 16 | infinity | 0.0007 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2278E-05 | 5.9689E-08 | -6.0642E-10 | 4.5981E-12 | -1.5098E-14 | 2.2978E-17 |
| 2 | 0 | 7.2983E-06 | 1.5581E-07 | -1.5411E-09 | 6.2181E-12 | 2.6556E-14 | -1.1399E-16 |
| 4 | 0 | -7.2983E-06 | -1.5581E-07 | 1.5411E-09 | -6.2181E-12 | -2.6556E-14 | 1.1399E-16 |
| 5 | 0 | -1.2278E-05 | -5.9689E-08 | 6.0642E-10 | -4.5981E-12 | 1.5098E-14 | -2.2978E-17 |
| 13 | 0 | -1.8416E-06 | 1.8305E-10 | -8.9895E-14 | 1.1557E-17 | 7.6324E-21 | -1.3759E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.1 | mm | 0.0982 | printed | Table 16 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 19.96 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
