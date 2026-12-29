# Wide-angle projection lens with a long back distance, 41.06 mm, F/2.87

- lens: US5218480A/table-5
- source: US5218480A
- example: Table 5, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.06
- f_number: 2.87
- half_field_deg: 41.6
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

- Object at a distance of 821.7067 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.7893 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 53.7244 | 29.0554 | air |  |
| 3 | -2413.095 | 6 | 1.49354 / 57.34 |  |
| 4 | 77.5337 | 12.1062 | air | asphere |
| 5 | -439.4338 | 5 | 1.49354 / 57.34 | asphere |
| 6 | -470.1938 | 47.7318 | air |  |
| 7 | -119.3178 | 2 | 1.74690 / 49.00 |  |
| 8 | 21.755 | 14.5 | 1.81264 / 25.27 |  |
| 9 | -151.4782 | 1 | air |  |
| 10 | 128.5317 | 11 | 1.57829 / 41.25 |  |
| 11 | -26.9117 | 2 | 1.83930 / 37.05 |  |
| 12 | 49.716 | 21.45 | air |  |
| 13 | infinity | -20.9413 | air | stop |
| 14 | 43.9925 | 16.1897 | 1.51978 / 51.91 |  |
| 15 | -24.1324 | 2 | 1.81264 / 25.27 |  |
| 16 | 214.6256 | 2.6536 | air |  |
| 17 | 149.7545 | 18.5051 | 1.51872 / 64.02 |  |
| 18 | -44.8523 | 0.2 | air |  |
| 19 | -63.4312 | 5 | 1.49354 / 57.34 |  |
| 20 | -57.8218 | 0.2 | air | asphere |
| 21 | -571.4227 | 22.1721 | 1.51872 / 64.02 |  |
| 22 | -48.3718 | 170 | air |  |
| 23 | infinity | 3.5 | 1.51872 / 64.02 |  |
| 24 | infinity | 0.001 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.1353E-07 | 2.6733E-11 | -1.2926E-13 | 8.0374E-17 | -2.1787E-20 | 2.8735E-24 |
| 4 | 0 | -1.4186E-06 | -2.4254E-09 | 2.0304E-12 | -2.0978E-15 | 2.7671E-18 | -1.1348E-21 |
| 5 | 0 | -2.2382E-06 | -2.6539E-09 | 3.4725E-12 | -2.8534E-16 | -8.611E-19 | 2.0518E-22 |
| 20 | 0 | 1.6311E-06 | 7.6203E-10 | 5.8142E-13 | 1.2553E-16 | -2.0767E-19 | 4.5314E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.06 | mm | 0.08212 | printed | Table 9 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: one term is printed as .12553E.15, with a dot for the minus sign of the exponent. It is
  0.12553E-15 here.
- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 21.45 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
