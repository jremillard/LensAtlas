# Projection lens for a rear projection monitor, 129.3 mm F/6, example 2

- lens: US7002753B2/example-2
- source: US7002753B2
- example: Example 2, Table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 129.296
- f_number: 6.0
- magnification: -0.2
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

- Object at a distance of 588.181 from surface 1.
- Stop: surface 5, diameter 36.427.
- Aperture: 36.427 mm diameter at the stop.
- Field: object heights up to 660.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.2194 | 7.5 | ACRYLIC | asphere |
| 2 | 56.0462 | 34.30089 | air | asphere |
| 3 | -241.6705 | 6 | STYRENE | asphere |
| 4 | 130747.3 | 52.59224 | air | asphere |
| 5 | infinity | 1.8569 | air | stop |
| 6 | 107.6616 | 12 | S-LAH60 |  |
| 7 | -156.1136 | 22.64923 | air |  |
| 8 | -217.9475 | 3.2 | S-TIH6 |  |
| 9 | 68.0229 | 20 | S-FSL5 |  |
| 10 | -135.5349 | 11.5 | air |  |
| 11 | -58.4417 | 8.5 | ACRYLIC | asphere |
| 12 | -52.0916 | 161.7321 | air | asphere |
| 13 | infinity | 5 | ACRYLIC |  |
| 14 | -130 | 10.00384 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-LAH60 1.83932,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.1921E-07 | -1.4169E-10 | 2.507E-14 | 1.5959E-18 | -1.2859E-21 | 1.7603E-25 |
| 2 | -0.039547 | 1.7534E-07 | -4.2537E-10 | 1.4729E-13 | -7.6936E-17 | -3.8396E-21 | 1.9069E-24 |
| 3 | 0 | -2.6406E-08 | -1.7369E-11 | -2.4625E-14 | 4.3962E-18 | 6.4452E-21 | -7.1142E-25 |
| 4 | 0 | 9.8219E-07 | -1.6069E-11 | 4.2475E-14 | 1.6398E-16 | -1.0201E-19 | 3.5725E-23 |
| 11 | 0 | -1.2463E-06 | -8.6149E-10 | 9.7452E-14 | 5.6548E-17 | -3.5521E-20 | 9.8697E-23 |
| 12 | -0.72657 | -9.8197E-07 | -1.5899E-10 | -2.6721E-13 | 1.0635E-16 | 1.0765E-19 | -7.0502E-24 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 129.296 | mm | 0.517 | printed | Table 2 |
| magnification | magnification |  | -0.2 |  | 0.0005 | printed | Table 2 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0055306 | 1/mm | 1.1e-05 | printed | Table 2 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0024664 | 1/mm | 4.9e-06 | printed | Table 2 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.012899 | 1/mm | 2.6e-05 | printed | Table 2 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.015754 | 1/mm | 3.2e-05 | printed | Table 2 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.010451 | 1/mm | 2.1e-05 | printed | Table 2 |
| element_6 | power of a single lens | surfaces 11 and 12 | 0.0014857 | 1/mm | 3e-06 | printed | Table 2 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0037983 | 1/mm | 7.6e-06 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 10.0038.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 588.181 mm in front of surface 1. Its half height is printed as 660.4
  mm, that of the picture is 132.1 mm (a panel in a rear projection monitor).
- Printed stop diameter: 36.427.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
