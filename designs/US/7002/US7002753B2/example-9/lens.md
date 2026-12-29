# Projection lens for a rear projection monitor, 170.9 mm F/8, example 9

- lens: US7002753B2/example-9
- source: US7002753B2
- example: Example 9, Table 9, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 170.928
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

- Object at a distance of 641.551 from surface 1.
- Stop: surface 5, diameter 33.073.
- Aperture: 33.073 mm diameter at the stop.
- Field: object heights up to 660.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.3287 | 6 | ACRYLIC | asphere |
| 2 | 66.1364 | 24.84996 | air | asphere |
| 3 | -214.3693 | 6 | STYRENE | asphere |
| 4 | -496.9632 | 54.15163 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 108.4953 | 7 | S-LAM3 |  |
| 7 | -129.5536 | 28.89147 | air |  |
| 8 | -514.9892 | 3 | S-TIH6 |  |
| 9 | 95.0696 | 10 | S-FSL5 |  |
| 10 | -393.3115 | 21.80206 | air |  |
| 11 | -67.1037 | 6 | ACRYLIC | asphere |
| 12 | -76.9841 | 165.2632 | air | asphere |
| 13 | infinity | 6.2 | ACRYLIC |  |
| 14 | -130 | 15.00088 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-LAM3 1.72056,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.2482E-07 | -2.1613E-11 | 1.0591E-14 | 1.5679E-18 | 2.0005E-22 | -7.8114E-26 |
| 2 | -0.039547 | 9.9987E-08 | -2.4123E-10 | 3.6729E-14 | -1.3731E-17 | -6.1726E-21 | 2.0133E-24 |
| 3 | 0 | -1.5056E-07 | -1.1192E-11 | 2.4849E-14 | 2.1932E-17 | 5.1684E-21 | -4.1736E-24 |
| 4 | 0 | 9.0123E-07 | 1.163E-10 | 6.6039E-14 | 8.1894E-17 | -1.6775E-20 | 1.3048E-23 |
| 11 | 0 | -1.3235E-06 | -4.3404E-10 | -5.7712E-14 | -4.4624E-17 | -1.2254E-20 | 1.1853E-23 |
| 12 | -0.72657 | -5.7464E-07 | -1.4213E-11 | -2.8368E-15 | 4.8037E-17 | -1.2352E-20 | -4.1708E-24 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170.928 | mm | 0.684 | printed | Table 9 |
| magnification | magnification |  | -0.248 |  | 0.0005 | printed | Table 9 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0048623 | 1/mm | 9.7e-06 | printed | Table 9 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0015657 | 1/mm | 3.1e-06 | printed | Table 9 |
| element_3 | power of a single lens | surfaces 6 and 7 | 0.012053 | 1/mm | 2.4e-05 | printed | Table 9 |
| element_4 | power of a single lens | surfaces 8 and 9 | -0.010148 | 1/mm | 2e-05 | printed | Table 9 |
| element_5 | power of a single lens | surfaces 9 and 10 | 0.0063458 | 1/mm | 1.3e-05 | printed | Table 9 |
| element_6 | power of a single lens | surfaces 11 and 12 | -0.00075483 | 1/mm | 1.5e-06 | printed | Table 9 |
| element_7 | power of a single lens | surfaces 13 and 14 | 0.0037983 | 1/mm | 7.6e-06 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 15.0009.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 641.551 mm in front of surface 1. Its half height is printed as 660.4
  mm, that of the picture is 163.8 mm (a panel in a rear projection monitor).
- Printed stop diameter: 33.073.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
