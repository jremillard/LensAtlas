# Projection lens for a rear projection monitor, 84.34 mm F/4, example 6

- lens: US7002753B2/example-6
- source: US7002753B2
- example: Example 6, Table 6, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.3371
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

- Object at a distance of 440.474 from surface 1.
- Stop: surface 5, diameter 36.258.
- Aperture: 36.258 mm diameter at the stop.
- Field: object heights up to 508.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.164 | 5.5 | ACRYLIC | asphere |
| 2 | 37.5879 | 26.32587 | air | asphere |
| 3 | -230.518 | 4.5 | NAS | asphere |
| 4 | 327.2455 | 32.69226 | air | asphere |
| 5 | infinity | 2 | air | stop |
| 6 | 70.6667 | 9 | S-LAM66 |  |
| 7 | -115.0674 | 13.77648 | air |  |
| 8 | -116.6265 | 2.5 | S-TIH6 |  |
| 9 | 48.5101 | 15 | S-FSL5 |  |
| 10 | -68.3708 | 7 | air |  |
| 11 | -41.8443 | 6 | ACRYLIC | asphere |
| 12 | -34.5169 | 118.1496 | air | asphere |
| 13 | infinity | 3 | ACRYLIC |  |
| 14 | -100 | 5.00229 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, NAS 1.56932, S-LAM66 1.80642,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7965E-06 | -1.0343E-09 | 3.8482E-13 | 3.9158E-17 | -1.0648E-19 | 3.1223E-23 |
| 2 | -0.039547 | 7.7923E-07 | -2.5956E-09 | 2.5024E-12 | -2.6735E-15 | -2.4077E-19 | 3.4099E-22 |
| 3 | 0 | 9.4594E-08 | -1.9518E-11 | -2.2169E-13 | 2.0919E-16 | 5.5647E-19 | -2.275E-22 |
| 4 | 0 | 2.9309E-06 | -9.5395E-11 | 4.1607E-13 | 5.7614E-15 | -6.4864E-18 | 3.8284E-21 |
| 11 | 0 | -3.5617E-06 | -7.2305E-09 | 1.5497E-12 | 2.4782E-15 | -2.3639E-18 | 1.2345E-20 |
| 12 | -0.72657 | -3.3117E-06 | -1.361E-09 | -5.8027E-12 | 2.374E-15 | 7.7167E-18 | 6.3706E-22 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.3371 | mm | 0.337 | printed | Table 6 |
| magnification | magnification |  | -0.1757 |  | 0.0005 | printed | Table 6 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0080195 | 1/mm | 1.6e-05 | printed | Table 6 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0042218 | 1/mm | 8.4e-06 | printed | Table 6 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.018021 | 1/mm | 3.6e-05 | printed | Table 6 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.023881 | 1/mm | 4.8e-05 | printed | Table 6 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.016511 | 1/mm | 3.3e-05 | printed | Table 6 |
| element_6 | power of a single lens | surfaces 11 and 12 | 0.0031831 | 1/mm | 6.4e-06 | printed | Table 6 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0049378 | 1/mm | 9.9e-06 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 440.474 mm in front of surface 1. Its half height is printed as 508 mm,
  that of the picture is 89.26 mm (a panel in a rear projection monitor).
- Printed stop diameter: 36.258.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
