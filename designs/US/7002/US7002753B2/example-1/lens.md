# Projection lens for a rear projection monitor, 88.79 mm F/4, example 1

- lens: US7002753B2/example-1
- source: US7002753B2
- example: Example 1, Table 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 88.7945
- f_number: 4.0
- magnification: -0.1757
- object_field_mm: 1016.0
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

- Object at a distance of 466.092 from surface 1.
- Stop: surface 5, diameter 35.489.
- Aperture: 35.489 mm diameter at the stop.
- Field: object heights up to 508.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.8652 | 4.93053 | ACRYLIC | asphere |
| 2 | 36.8568 | 22.21431 | air | asphere |
| 3 | -137.4044 | 3.94442 | STYRENE | asphere |
| 4 | 36825.73 | 28.02358 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 76.5188 | 9 | S-LAH60 |  |
| 7 | -100.4771 | 14.9457 | air |  |
| 8 | -118.6745 | 2.10369 | S-TIH6 |  |
| 9 | 42.3008 | 15 | S-BAL2 |  |
| 10 | -116.9366 | 7.56015 | air |  |
| 11 | -40.1673 | 5.58793 | ACRYLIC | asphere |
| 12 | -31.3642 | 111.317 | air | asphere |
| 13 | infinity | 3.28702 | ACRYLIC |  |
| 14 | -85.4625 | 5.0011 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-LAH60 1.83932,
S-TIH6 1.81264, S-BAL2 1.57366. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6902E-06 | -1.1881E-09 | 4.7889E-13 | 6.092E-17 | -1.3247E-19 | 3.841E-23 |
| 2 | -0.039547 | 7.9129E-07 | -3.4931E-09 | 2.8095E-12 | -3.3595E-15 | -4.5331E-19 | 4.2323E-22 |
| 3 | 0 | -8.5962E-08 | -9.0279E-11 | -3.5294E-13 | 2.2646E-16 | 6.015E-19 | -3.0941E-22 |
| 4 | 0 | 2.8974E-06 | 4.3473E-10 | 5.6391E-13 | 6.3838E-15 | -1.1068E-17 | 8.7227E-21 |
| 11 | 0 | -4.6342E-06 | -7.6732E-09 | 3.304E-12 | 4.4011E-15 | -3.7987E-18 | 1.6378E-20 |
| 12 | -0.72657 | -4.2455E-06 | -2.125E-09 | -6.438E-12 | 3.9202E-15 | 1.1611E-17 | 7.5125E-22 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88.7945 | mm | 0.355 | printed | Table 1 |
| magnification | magnification |  | -0.1757 |  | 0.0005 | printed | Table 1 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0078449 | 1/mm | 1.6e-05 | printed | Table 1 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0043462 | 1/mm | 8.7e-06 | printed | Table 1 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.018874 | 1/mm | 3.8e-05 | printed | Table 1 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.026211 | 1/mm | 5.2e-05 | printed | Table 1 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.017833 | 1/mm | 3.6e-05 | printed | Table 1 |
| element_6 | power of a single lens | surfaces 11 and 12 | 0.0041743 | 1/mm | 8.3e-06 | printed | Table 1 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0057777 | 1/mm | 1.2e-05 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 85.4625 for the radius of the Fresnel surface, without the minus sign.
  The printed power of this lens (0.0057777) and the focal length 88.79 need -85.4625; with it both
  follow in all digits. All other examples have the minus sign.
- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 466.092 mm in front of surface 1. Its half height is printed as 508 mm,
  that of the picture is 89.26 mm (a panel in a rear projection monitor).
- Printed stop diameter: 35.489.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
