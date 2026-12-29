# Projection lens for a rear projection monitor, 85.72 mm F/4.62, example 7

- lens: US7002753B2/example-7
- source: US7002753B2
- example: Example 7, Table 7, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 85.7199
- f_number: 4.62
- magnification: -0.1152
- object_field_mm: 1561.58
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

- Object at a distance of 706.58 from surface 1.
- Stop: surface 5, diameter 34.403.
- Aperture: 34.403 mm diameter at the stop.
- Field: object heights up to 780.79.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.7661 | 5.5 | ACRYLIC | asphere |
| 2 | 37.2931 | 26.02508 | air | asphere |
| 3 | -140.0141 | 4.5 | STYRENE | asphere |
| 4 | 6965.584 | 40.11823 | air | asphere |
| 5 | infinity | -4.78181 | air | stop |
| 6 | 64.6155 | 8 | LAM7 |  |
| 7 | -135.0031 | 18.00242 | air |  |
| 8 | -224.2957 | 2.5 | S-TIH6 |  |
| 9 | 44.2473 | 15 | S-FSL5 |  |
| 10 | -59.2993 | 6 | air |  |
| 11 | -33.7804 | 6 | ACRYLIC | asphere |
| 12 | -34.8787 | 114.9214 | air | asphere |
| 13 | infinity | 3 | ACRYLIC |  |
| 14 | -100 | 5.05582 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, LAM7 1.75453,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2764E-06 | -7.7021E-10 | 3.8376E-13 | 1.6319E-17 | -1.0731E-19 | 3.7101E-23 |
| 2 | -0.039547 | -1.2308E-07 | -1.7255E-09 | 1.902E-12 | -2.6868E-15 | -1.7251E-19 | 3.6916E-22 |
| 3 | 0 | 2.262E-07 | -2.3695E-10 | -3.6687E-13 | 3.0616E-16 | 7.3661E-19 | -3.6454E-22 |
| 4 | 0 | 2.6449E-06 | -1.6486E-10 | 3.1694E-14 | 5.7633E-15 | -6.8953E-18 | 3.9386E-21 |
| 11 | 0 | -3.0996E-06 | -4.5377E-09 | 2.5145E-12 | 1.9829E-15 | -3.7589E-18 | 1.1609E-20 |
| 12 | -0.72657 | -3.2036E-06 | -2.6466E-10 | -3.6602E-12 | 3.2396E-15 | 6.1979E-18 | -2.5395E-21 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.7199 | mm | 0.343 | printed | Table 7 |
| magnification | magnification |  | -0.1152 |  | 0.0005 | printed | Table 7 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0084793 | 1/mm | 1.7e-05 | printed | Table 7 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0043356 | 1/mm | 8.7e-06 | printed | Table 7 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.016969 | 1/mm | 3.4e-05 | printed | Table 7 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.022081 | 1/mm | 4.4e-05 | printed | Table 7 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.018385 | 1/mm | 3.7e-05 | printed | Table 7 |
| element_6 | power of a single lens | surfaces 11 and 12 | 0.00037089 | 1/mm | 7.4e-07 | printed | Table 7 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0049378 | 1/mm | 9.9e-06 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 706.58 mm in front of surface 1. Its half height is printed as 780.79
  mm, that of the picture is 89.95 mm (a panel in a rear projection monitor).
- Printed stop diameter: 34.403.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
