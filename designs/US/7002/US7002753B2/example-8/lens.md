# Projection lens for a rear projection monitor, 84.64 mm F/4.56, example 8

- lens: US7002753B2/example-8
- source: US7002753B2
- example: Example 8, Table 8, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.6354
- f_number: 4.56
- magnification: -0.1137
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
- Stop: surface 7, diameter 30.362.
- Aperture: 30.362 mm diameter at the stop.
- Field: object heights up to 780.79.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.2922 | 5.5 | ACRYLIC | asphere |
| 2 | 37.5621 | 26.71513 | air | asphere |
| 3 | -91.1548 | 4.5 | STYRENE | asphere |
| 4 | 815.625 | 25.11702 | air | asphere |
| 5 | 71.1566 | 10 | LAM7 |  |
| 6 | -141.9667 | 9.1951 | air |  |
| 7 | infinity | 13.33371 | air | stop |
| 8 | 5825.678 | 12 | S-NSL3 |  |
| 9 | -35.4927 | 2.5 | S-TIH6 |  |
| 10 | -343.9931 | 4.99551 | air |  |
| 11 | -57.7633 | 8 | ACRYLIC | asphere |
| 12 | -31.8511 | 120.0577 | air | asphere |
| 13 | infinity | 3 | ACRYLIC |  |
| 14 | -100 | 5.00407 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, LAM7 1.75453,
S-NSL3 1.52033, S-TIH6 1.81264. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.3663E-06 | -7.2971E-10 | 3.4739E-13 | 6.4405E-18 | -1.0543E-19 | 3.8994E-23 |
| 2 | -0.039547 | 6.2351E-08 | -1.7631E-09 | 2.0457E-12 | -2.7025E-15 | -2.544E-19 | 3.0154E-22 |
| 3 | 0 | -1.7792E-08 | -2.8884E-10 | -3.9648E-13 | 3.0951E-16 | 7.2473E-19 | -3.6214E-22 |
| 4 | 0 | 2.0068E-06 | -2.8238E-10 | -4.4828E-13 | 5.6264E-15 | -7.0143E-18 | 3.8836E-21 |
| 11 | 0 | -3.9433E-06 | -4.3889E-09 | 4.3142E-12 | 6.7264E-15 | 9.2526E-18 | 7.5354E-21 |
| 12 | -0.72657 | -2.8029E-06 | -9.1027E-10 | -4.34E-12 | 3.2915E-15 | 1.1406E-17 | 1.2606E-20 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.6354 | mm | 0.339 | printed | Table 8 |
| magnification | magnification |  | -0.1137 |  | 0.0005 | printed | Table 8 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.008229 | 1/mm | 1.6e-05 | printed | Table 8 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0072697 | 1/mm | 1.5e-05 | printed | Table 8 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.015597 | 1/mm | 3.1e-05 | printed | Table 8 |
| element_4 | power of a single lens | surfaces 8 and 9 | 0.014739 | 1/mm | 2.9e-05 | printed | Table 8 |
| element_5 | power of a single lens | surfaces 9 and 10 | -0.020459 | 1/mm | 4.1e-05 | printed | Table 8 |
| element_6 | power of a single lens | surfaces 11 and 12 | 0.0076641 | 1/mm | 1.5e-05 | printed | Table 8 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0049378 | 1/mm | 9.9e-06 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 706.58 mm in front of surface 1. Its half height is printed as 780.79
  mm, that of the picture is 88.78 mm (a panel in a rear projection monitor).
- Printed stop diameter: 30.362.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
