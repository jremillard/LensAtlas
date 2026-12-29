# Projection lens for a rear projection monitor, 127.3 mm F/6, example 4

- lens: US7002753B2/example-4
- source: US7002753B2
- example: Example 4, Table 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 127.262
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

- Object at a distance of 585.975 from surface 1.
- Stop: surface 5, diameter 37.37.
- Aperture: 37.37 mm diameter at the stop.
- Field: object heights up to 660.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.1534 | 7 | ACRYLIC | asphere |
| 2 | 55.9573 | 37.12445 | air | asphere |
| 3 | -311.4152 | 6 | STYRENE | asphere |
| 4 | 616.7119 | 48.27261 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 88.7846 | 13.374 | S-BAH28 |  |
| 7 | -166.1071 | 25.22543 | air |  |
| 8 | -237.5918 | 3.715 | S-TIH6 |  |
| 9 | 70.5708 | 22.29 | S-FSL5 |  |
| 10 | -82.3089 | 10.402 | air |  |
| 11 | -51.6791 | 8.916 | ACRYLIC | asphere |
| 12 | -55.5693 | 166.1314 | air | asphere |
| 13 | infinity | 4.458 | ACRYLIC |  |
| 14 | -148.6 | 9.92784 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-BAH28 1.72793,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.5542E-07 | -1.4135E-10 | 2.4172E-14 | 1.2234E-18 | -1.35E-21 | 1.7631E-25 |
| 2 | -0.039547 | 1.8005E-07 | -3.3979E-10 | 1.4978E-13 | -7.8169E-17 | -3.9974E-21 | 1.6767E-24 |
| 3 | 0 | 5.5992E-09 | -4.3909E-13 | -2.8727E-14 | -1.8376E-19 | 3.7384E-21 | -2.2208E-25 |
| 4 | 0 | 9.9934E-07 | -7.5851E-11 | 4.9858E-14 | 1.7606E-16 | -9.055E-20 | 1.5339E-23 |
| 11 | 0 | -1.3055E-06 | -1.0674E-09 | 1.0318E-14 | -3.1229E-19 | -6.1009E-20 | 1.0654E-22 |
| 12 | -0.72657 | -1.1167E-06 | -1.2571E-10 | -2.9238E-13 | 9.29E-17 | 9.8782E-20 | -1.18E-23 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 127.262 | mm | 0.509 | printed | Table 4 |
| magnification | magnification |  | -0.2 |  | 0.0005 | printed | Table 4 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.006047 | 1/mm | 1.2e-05 | printed | Table 4 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0028821 | 1/mm | 5.8e-06 | printed | Table 4 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.012303 | 1/mm | 2.5e-05 | printed | Table 4 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.015016 | 1/mm | 3e-05 | printed | Table 4 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.012258 | 1/mm | 2.5e-05 | printed | Table 4 |
| element_6 | power of a single lens | surfaces 11 and 12 | -0.00016214 | 1/mm | 3.2e-07 | printed | Table 4 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0033229 | 1/mm | 6.6e-06 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 585.975 mm in front of surface 1. Its half height is printed as 660.4
  mm, that of the picture is 132.1 mm (a panel in a rear projection monitor).
- Printed stop diameter: 37.37.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
