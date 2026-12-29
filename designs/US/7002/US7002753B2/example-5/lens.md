# Projection lens for a rear projection monitor, 83.41 mm F/4.75, example 5

- lens: US7002753B2/example-5
- source: US7002753B2
- example: Example 5, Table 5, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 83.4101
- f_number: 4.75
- magnification: -0.1184
- object_field_mm: 1561.58
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for monitors that project from behind with a big liquid crystal panel, by 3M. It has a wide
field and room for a mirror behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 706.58 from surface 1.
- Stop: surface 7, diameter 29.688.
- Aperture: 29.688 mm diameter at the stop.
- Field: object heights up to 780.79.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.3135 | 5.5 | ACRYLIC | asphere |
| 2 | 37.3704 | 26.87716 | air | asphere |
| 3 | -104.8318 | 4.5 | STYRENE | asphere |
| 4 | -566.5882 | 22.1692 | air | asphere |
| 5 | 82.6919 | 8 | S-LAL8 |  |
| 6 | -172.1754 | 8.27182 | air |  |
| 7 | infinity | 25.30855 | air | stop |
| 8 | -53.8297 | 6 | ACRYLIC | asphere |
| 9 | -31.3113 | 1.11 | air | asphere |
| 10 | -6014.279 | 12 | S-FSL5 |  |
| 11 | -48.209 | 2.5 | S-TIH6 |  |
| 12 | -200.0814 | 115.78167 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-LAL8 1.71615,
S-FSL5 1.48915, S-TIH6 1.81264. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6914E-06 | -8.1946E-10 | 3.6405E-13 | 2.7667E-17 | -1.0762E-19 | 3.5704E-23 |
| 2 | -0.039547 | 2.5396E-07 | -1.3857E-09 | 2.0227E-12 | -2.6768E-15 | -2.5275E-19 | 2.4112E-22 |
| 3 | 0 | -5.6233E-08 | -3.6837E-10 | -3.5247E-13 | 3.4946E-16 | 7.9557E-19 | -4.1882E-22 |
| 4 | 0 | 2.1606E-06 | -5.8182E-10 | -6.1924E-13 | 5.9161E-15 | -7.0468E-18 | 3.9078E-21 |
| 8 | 0 | -3.5183E-06 | -5.172E-09 | 4.2001E-12 | 1.8739E-14 | 2.6471E-17 | 7.4945E-21 |
| 9 | -0.72657 | -2.6671E-06 | -1.3137E-09 | -2.6658E-12 | -1.7201E-15 | 4.6175E-17 | 2.1987E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.4101 | mm | 0.334 | printed | Table 5 |
| magnification | magnification |  | -0.1184 |  | 0.0005 | printed | Table 5 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0089448 | 1/mm | 1.8e-05 | printed | Table 5 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0046084 | 1/mm | 9.2e-06 | printed | Table 5 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.012652 | 1/mm | 2.5e-05 | printed | Table 5 |
| element_4 | power of a single lens | surfaces 8 and 9 | 0.007178 | 1/mm | 1.4e-05 | printed | Table 5 |
| element_5 | power of a single lens | surfaces 10 and 11 | 0.010072 | 1/mm | 2e-05 | printed | Table 5 |
| element_6 | power of a single lens | surfaces 11 and 12 | -0.012701 | 1/mm | 2.5e-05 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 115.782.
- The object is the screen, 706.58 mm in front of surface 1. Its half height is printed as 780.79
  mm, that of the picture is 92.45 mm (a panel in a rear projection monitor).
- Printed stop diameter: 29.688.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
