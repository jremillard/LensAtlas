# Wide-angle projection lens with even light, 35.1 mm, F/2.5

- lens: US5200861A/table-10
- source: US5200861A
- example: Table 10, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 35.1
- f_number: 2.5
- half_field_deg: 34.5
- magnification: -0.03192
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

- Object at a distance of 1088.93 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8037 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 15.6695 | 4.88 | air | asphere |
| 3 | infinity | 4.9117 | air | stop |
| 4 | -15.6695 | 7 | 1.49354 / 57.34 | asphere |
| 5 | -20.8037 | 4.1854 | air | asphere |
| 6 | -58.7254 | 2 | 1.81265 / 25.24 |  |
| 7 | 45.6125 | 19 | 1.59142 / 61.04 |  |
| 8 | -26.2048 | 0.2 | air |  |
| 9 | 55.448 | 15 | 1.49354 / 57.34 | asphere |
| 10 | -62.0211 | 46.7889 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.9784E-05 | 9.5956E-08 | -2.4429E-09 | 7.5904E-11 | -6.8347E-13 | 2.6622E-15 |
| 2 | 0 | 9.562E-05 | 9.2168E-07 | -1.5033E-08 | 3.8714E-10 | -3.5523E-12 | 3.9766E-14 |
| 4 | 0 | -9.562E-05 | -9.2168E-07 | 1.5033E-08 | -3.8714E-10 | 3.5523E-12 | -3.9766E-14 |
| 5 | 0 | -5.9784E-05 | -9.5956E-08 | 2.4429E-09 | -7.5904E-11 | 6.8347E-13 | -2.6622E-15 |
| 9 | 0 | -4.6541E-06 | -3.6875E-10 | 1.2314E-11 | -2.8312E-14 | 3.0082E-17 | -1.2218E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.1 | mm | 0.0702 | printed | Table 16 |
| magnification | magnification |  | -0.03192 |  | 0.000128 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 11.88 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
