# Projection lens for a rear projection monitor, 129.2 mm F/6, example 3

- lens: US7002753B2/example-3
- source: US7002753B2
- example: Example 3, Table 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 129.233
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

- Object at a distance of 587.669 from surface 1.
- Stop: surface 5, diameter 35.73.
- Aperture: 35.73 mm diameter at the stop.
- Field: object heights up to 660.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.5875 | 7.5 | ACRYLIC | asphere |
| 2 | 56.2822 | 34.44677 | air | asphere |
| 3 | -226.7605 | 6 | NAS | asphere |
| 4 | -83512.02 | 48.83702 | air | asphere |
| 5 | infinity | 3.08303 | air | stop |
| 6 | 108.6483 | 12 | S-LAH60 |  |
| 7 | -155.9742 | 20.41136 | air |  |
| 8 | -231.8046 | 3.2 | S-TIH6 |  |
| 9 | 69.6695 | 20 | S-FSL5 |  |
| 10 | -186.6792 | 11.5 | air |  |
| 11 | -68.8958 | 8.5 | ACRYLIC | asphere |
| 12 | -53.5439 | 166.8575 | air | asphere |
| 13 | infinity | 5 | ACRYLIC |  |
| 14 | -130 | 10.00062 | air | Fresnel surface, asphere |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, NAS 1.56932, S-LAH60 1.83932,
S-TIH6 1.81264, S-FSL5 1.48915. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.0215E-07 | -1.3626E-10 | 2.4969E-14 | 1.4778E-18 | -1.3152E-21 | 1.7208E-25 |
| 2 | -0.039547 | 1.4344E-07 | -4.1991E-10 | 1.4743E-13 | -7.6239E-17 | -3.7373E-21 | 1.9241E-24 |
| 3 | 0 | -1.9343E-08 | -9.5155E-12 | -2.2939E-14 | 4.7688E-18 | 6.3601E-21 | -1.1006E-24 |
| 4 | 0 | 1.0102E-06 | 1.6231E-11 | 4.6262E-14 | 1.5936E-16 | -1.0202E-19 | 3.6344E-23 |
| 11 | 0 | -1.2542E-06 | -8.4103E-10 | 1.0797E-13 | 5.3568E-17 | -3.8487E-20 | 9.342E-23 |
| 12 | -0.72657 | -9.1304E-07 | -1.7016E-10 | -2.888E-13 | 9.6122E-17 | 1.083E-19 | 3.4091E-24 |
| 14 | -1 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 129.233 | mm | 0.517 | printed | Table 3 |
| magnification | magnification |  | -0.2 |  | 0.0005 | printed | Table 3 |
| element_1 | power of a single lens | surfaces 3 and 4 | -0.0025038 | 1/mm | 5e-06 | printed | Table 3 |
| element_2 | power of a single lens | surfaces 6 and 7 | 0.012835 | 1/mm | 2.6e-05 | printed | Table 3 |
| element_3 | power of a single lens | surfaces 8 and 9 | -0.015242 | 1/mm | 3e-05 | printed | Table 3 |
| element_4 | power of a single lens | surfaces 9 and 10 | 0.0093941 | 1/mm | 1.9e-05 | printed | Table 3 |
| element_5 | power of a single lens | surfaces 11 and 12 | 0.002431 | 1/mm | 4.9e-06 | printed | Table 3 |
| element_6 | power of a single lens | surfaces 13 and 14 | 0.0037983 | 1/mm | 7.6e-06 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the first lens the patent prints the power -0.0055306; the table gives -0.0055630. The printed
  focal length of the whole lens follows from the table, so the misprint is in the power.
- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 10.0006.
- Surface 14 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K of this row. A calculation takes the plane for the place where a ray
  hits, and the curve for the slope.
- The object is the screen, 587.669 mm in front of surface 1. Its half height is printed as 660.4
  mm, that of the picture is 132.1 mm (a panel in a rear projection monitor).
- Printed stop diameter: 35.73.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
