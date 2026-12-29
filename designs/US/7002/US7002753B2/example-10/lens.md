# Projection lens for a rear projection monitor, 169.1 mm F/8, example 10

- lens: US7002753B2/example-10
- source: US7002753B2
- example: Example 10, Table 10, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 169.073
- f_number: 8.0
- magnification: -0.248
- object_field_mm: 1320.8
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for monitors that project from behind with a big liquid crystal panel, by 3M. It has a wide
field and room for a mirror behind it. A large flat Fresnel lens near the panel makes the light go
straight through the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 641.827 from surface 1.
- Stop: surface 5, diameter 33.416.
- Aperture: 33.416 mm diameter at the stop.
- Field: object heights up to 660.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.2072 | 6 | ACRYLIC | asphere |
| 2 | 59.3331 | 22.32865 | air | asphere |
| 3 | -283.4921 | 6 | STYRENE | asphere |
| 4 | -274.7015 | 56.12022 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 104.705 | 7 | S-BAH27 |  |
| 7 | -122.1513 | 19.4194 | air |  |
| 8 | -658.7906 | 3.968 | S-TIH6 |  |
| 9 | 80.1333 | 12 | S-FSL5 |  |
| 10 | -293.1384 | 30.12323 | air |  |
| 11 | -64.0961 | 6 | ACRYLIC | asphere |
| 12 | -83.1455 | 164.0162 | air | asphere |
| 13 | infinity | 6.2 | ACRYLIC |  |
| 14 | -135 | 14.98035 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-BAH27 1.70557,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3619E-07 | -9.8974E-12 | 1.2031E-14 | 1.4595E-18 | 1.8561E-22 | -4.0125E-26 |
| 2 | -0.039547 | -1.5725E-07 | -2.6487E-10 | 1.5765E-14 | -2.011E-17 | -8.039E-21 | 1.1174E-24 |
| 3 | 0 | -1.8009E-07 | 3.5484E-12 | 2.5341E-14 | 2.6061E-17 | 6.2369E-21 | -5.5936E-24 |
| 4 | 0 | 8.3573E-07 | 1.6782E-10 | 9.3073E-14 | 8.2129E-17 | -2.0601E-20 | 2.0068E-23 |
| 11 | 0 | -1.2181E-06 | -5.7741E-10 | -6.6345E-14 | -1.9375E-17 | -1.1559E-20 | -8.4347E-24 |
| 12 | -0.72657 | -5.5249E-07 | -4.6154E-11 | -2.774E-14 | 3.9365E-17 | 1.3688E-20 | -5.0708E-24 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 169.073 | mm | 0.676 | printed | Table 10 |
| magnification | magnification |  | -0.248 |  | 0.0005 | printed | Table 10 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0063459 | 1/mm | 1.3e-05 | printed | Table 10 |
| element_2 | power of a single lens | surfaces 3 and 4 | 8.4256e-05 | 1/mm | 2e-07 | printed | Table 10 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.012355 | 1/mm | 2.5e-05 | printed | Table 10 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.011402 | 1/mm | 2.3e-05 | printed | Table 10 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.0076907 | 1/mm | 1.5e-05 | printed | Table 10 |
| element_6 | power of a single lens | surfaces 11 and 12 | -0.0015812 | 1/mm | 3.2e-06 | printed | Table 10 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0036576 | 1/mm | 7.3e-06 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 14.9804.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 641.827 mm in front of surface 1. Its half height is printed as 660.4
  mm, that of the picture is 163.8 mm (a panel in a rear projection monitor).
- Printed stop diameter: 33.416.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
