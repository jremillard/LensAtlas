# Wide-angle projection lens with a long back distance, 89.97 mm, F/4.37

- lens: US5218480A/table-4
- source: US5218480A
- example: Table 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.97
- f_number: 4.37
- half_field_deg: 28.0
- magnification: -0.03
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

- Object at a distance of 2916.327 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.5495 | 15 | 1.48951 / 49.93 |  |
| 2 | -2439.08 | 0 | air |  |
| 3 | 146.7255 | 5.5 | 1.71615 / 53.68 |  |
| 4 | 61.2762 | 80.1134 | air |  |
| 5 | 118.8177 | 3 | 1.71615 / 53.68 |  |
| 6 | 28.3211 | 15 | 1.72733 / 29.16 |  |
| 7 | 56.1212 | 45.12 | air |  |
| 8 | infinity | 14.9999 | air | stop |
| 9 | -449.4696 | 12 | 1.51872 / 64.02 |  |
| 10 | -37.7949 | 3 | 1.81264 / 25.27 |  |
| 11 | -80.3022 | 13.3733 | air |  |
| 12 | -64.1311 | 10 | 1.49354 / 57.34 | asphere |
| 13 | -71.9387 | 1 | air |  |
| 14 | -250.9194 | 12 | 1.51872 / 64.02 |  |
| 15 | -51.3697 | 231.5135 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.1683E-06 | -3.4876E-10 | -6.8143E-14 | -6.8563E-16 | 6.2876E-19 | -3.3575E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.97 | mm | 0.17994 | printed | Table 9 |
| magnification | magnification |  | -0.03 |  | 0.00012 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 45.12 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
