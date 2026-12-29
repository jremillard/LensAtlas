# Wide-angle projection lens with a long back distance, 91.52 mm, F/4.3

- lens: US5218480A/table-3
- source: US5218480A
- example: Table 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 91.52
- f_number: 4.3
- half_field_deg: 28.0
- magnification: -0.04744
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

- Object at a distance of 1885.086 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.8827 | 8 | 1.49354 / 57.34 | asphere |
| 2 | 47.0795 | 80.18 | air |  |
| 3 | -83.8357 | 3 | 1.79014 / 43.71 |  |
| 4 | 27.1015 | 12 | 1.79192 / 25.50 |  |
| 5 | -160.8239 | 11.78 | air |  |
| 6 | infinity | 3.9111 | air | stop |
| 7 | 376.5779 | 13 | 1.51872 / 64.02 |  |
| 8 | -29.542 | 3 | 1.81264 / 25.27 |  |
| 9 | -282.5645 | 9.9778 | air |  |
| 10 | -80.4535 | 9 | 1.49354 / 57.34 | asphere |
| 11 | -54.6521 | 1 | air |  |
| 12 | -360.6606 | 17 | 1.51872 / 64.02 |  |
| 13 | -46.7772 | 235.65 | air |  |
| 14 | infinity | 2.5 | 1.52458 / 59.20 |  |
| 15 | infinity | 0.7475847 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.0592E-07 | 1.6167E-11 | -2.8644E-14 | 3.622E-17 | -1.2681E-20 | 1.7418E-24 |
| 10 | 0 | -1.8003E-06 | 5.1642E-10 | -2.7362E-12 | 6.2083E-16 | 3.0851E-18 | -3.0618E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.52 | mm | 0.18304 | printed | Table 9 |
| magnification | magnification |  | -0.04744 |  | 0.00019 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no distance behind the last plate.
- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 11.78 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
