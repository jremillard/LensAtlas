# Projection lens for a rear projection monitor, 183.3 mm F/6, example 12

- lens: US7002753B2/example-12
- source: US7002753B2
- example: Example 12, Table 12, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 183.319
- f_number: 6.0
- magnification: -0.24
- object_field_mm: 1585.0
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

- Object at a distance of 678.082 from surface 1.
- Stop: surface 6, diameter 48.161.
- Aperture: 48.161 mm diameter at the stop.
- Field: object heights up to 792.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.7637 | 6.5 | ACRYLIC | asphere |
| 2 | 62.2847 | 30.73961 | air | asphere |
| 3 | -231.6253 | 6.5 | STYRENE | asphere |
| 4 | -577.604 | 57.80329 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.31575 | air | stop |
| 7 | 148.0523 | 9 | S-BAH27 |  |
| 8 | -119.6523 | 30.7613 | air |  |
| 9 | -165.7589 | 4 | S-TIH6 |  |
| 10 | 115.581 | 17 | S-NSL3 |  |
| 11 | -126.9626 | 37.16498 | air |  |
| 12 | -96.4014 | 7 | ACRYLIC | asphere |
| 13 | -89.5491 | 196.2903 | air | asphere |
| 14 | infinity | 2 | ACRYLIC |  |
| 15 | -125 | 15 | air | Fresnel surface, asphere |
| 16 | infinity | 1.8 | N-BK7 |  |
| 17 | infinity | 0.04128 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-BAH27 1.70557,
S-TIH6 1.81264, S-NSL3 1.52033, N-BK7 1.51872. S- names are glasses of Ohara, N-BK7 is a Schott
glass, LAM7 the older form of S-LAM7. The indices of the plastics are calculated from the printed
powers of the single lenses; those of the glasses are from the catalog and agree with the printed
powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.6491E-07 | -5.1379E-12 | 2.891E-15 | 1.4003E-19 | -4.7468E-23 | 3.3993E-26 |
| 2 | -0.039547 | 4.8188E-08 | -1.2494E-10 | -5.4518E-15 | -7.4403E-18 | -2.0186E-21 | -1.9195E-25 |
| 3 | 0 | 3.5359E-08 | 3.3287E-11 | 1.2428E-14 | -5.5119E-20 | -9.8146E-22 | 1.6775E-26 |
| 4 | 0 | 7.6687E-07 | 2.036E-10 | 1.8715E-14 | 2.0883E-17 | -3.1454E-21 | 5.6244E-24 |
| 12 | 0 | -1.578E-06 | -2.5812E-10 | -2.0488E-15 | 6.9872E-18 | 5.4533E-21 | -2.7725E-24 |
| 13 | -0.72657 | -1.2188E-06 | -1.2723E-10 | 4.7287E-15 | 1.3535E-17 | 1.8001E-21 | -4.8033E-25 |
| 15 | -1 | 7.5603E-08 | -5.0818E-12 | 1.4379E-16 | -1.4663E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 183.319 | mm | 0.733 | printed | Table 12 |
| magnification | magnification |  | -0.24 |  | 0.0005 | printed | Table 12 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.005148 | 1/mm | 1e-05 | printed | Table 12 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0015278 | 1/mm | 3.1e-06 | printed | Table 12 |
| element_3 | power of a single lens | surfaces 7 and 8 | 0.010514 | 1/mm | 2.1e-05 | printed | Table 12 |
| element_4 | power of a single lens | surfaces 9 and 10 | -0.012009 | 1/mm | 2.4e-05 | printed | Table 12 |
| element_5 | power of a single lens | surfaces 10 and 11 | 0.0083938 | 1/mm | 1.7e-05 | printed | Table 12 |
| element_6 | power of a single lens | surfaces 12 and 13 | 0.00052429 | 1/mm | 1e-06 | printed | Table 12 |
| element_7 | power of a single lens | surfaces 14 and 15 | 0.0039502 | 1/mm | 7.9e-06 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the conic constants for the surfaces 2, 12, 14, copied from another example. The
  marks in the table show that they belong to the surfaces 2, 13, 15.
- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 0.0412826.
- Surface 15 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K and the aspheric terms of this row. A calculation takes the plane for
  the place where a ray hits, and the curve for the slope.
- The object is the screen, 678.082 mm in front of surface 1. Its half height is printed as 792.5
  mm, that of the picture is 190.2 mm (a panel in a rear projection monitor).
- Printed stop diameter: 48.161.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
