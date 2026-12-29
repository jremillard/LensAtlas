# Projection lens for a rear projection monitor, 203.9 mm F/6, example 11

- lens: US7002753B2/example-11
- source: US7002753B2
- example: Example 11, Table 11, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 203.867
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

- Object at a distance of 765.653 from surface 1.
- Stop: surface 6, diameter 50.073.
- Aperture: 50.073 mm diameter at the stop.
- Field: object heights up to 792.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.723 | 6.5 | ACRYLIC | asphere |
| 2 | 69.4456 | 29.54708 | air | asphere |
| 3 | -222.9943 | 6.5 | STYRENE | asphere |
| 4 | -658.8382 | 26.04984 | air | asphere |
| 5 | infinity | 30 | air |  |
| 6 | infinity | 1.22147 | air | stop |
| 7 | 144.0267 | 10 | S-LAM3 |  |
| 8 | -124.6048 | 29.68391 | air |  |
| 9 | -198.3449 | 4 | S-TIH6 |  |
| 10 | 159.6097 | 14 | N-BK7 |  |
| 11 | -193.4253 | 41.53725 | air |  |
| 12 | -108.6317 | 7 | ACRYLIC | asphere |
| 13 | -121.6245 | 184.5155 | air | asphere |
| 14 | infinity | 2 | ACRYLIC |  |
| 15 | -125 | 15 | air | Fresnel surface, asphere |
| 16 | infinity | 1.8 | N-BK7 |  |
| 17 | infinity | 0.01327 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-LAM3 1.72056,
S-TIH6 1.81264, N-BK7 1.51872. S- names are glasses of Ohara, N-BK7 is a Schott glass, LAM7 the
older form of S-LAM7. The indices of the plastics are calculated from the printed powers of the
single lenses; those of the glasses are from the catalog and agree with the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5264E-07 | -2.3729E-12 | 4.7708E-15 | 4.8536E-19 | -2.7977E-23 | 1.4041E-26 |
| 2 | -0.039547 | -7.7682E-09 | -1.1227E-10 | 7.639E-15 | -3.5466E-18 | -1.305E-21 | -1.3674E-26 |
| 3 | 0 | -3.6287E-09 | 1.5885E-11 | 1.1955E-14 | 2.4914E-18 | -4.5688E-22 | -2.0648E-25 |
| 4 | 0 | 6.952E-07 | 1.4225E-10 | 2.6589E-14 | 2.0029E-17 | -2.6371E-21 | 3.4632E-24 |
| 12 | 0 | -1.5322E-06 | -2.3377E-10 | -1.1764E-14 | 2.2657E-18 | 4.5863E-21 | -1.4587E-24 |
| 13 | -0.72657 | -1.0456E-06 | -6.3778E-11 | 5.7635E-15 | 1.2749E-17 | 1.443E-21 | -5.474E-25 |
| 15 | -1 | 8.6128E-09 | -1.1176E-12 | 5.142E-17 | -7.0786E-22 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 203.867 | mm | 0.815 | printed | Table 11 |
| magnification | magnification |  | -0.24 |  | 0.0005 | printed | Table 11 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0039626 | 1/mm | 7.9e-06 | printed | Table 11 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0017552 | 1/mm | 3.5e-06 | printed | Table 11 |
| element_3 | power of a single lens | surfaces 7 and 8 | 0.010618 | 1/mm | 2.1e-05 | printed | Table 11 |
| element_4 | power of a single lens | surfaces 9 and 10 | -0.0092345 | 1/mm | 1.8e-05 | printed | Table 11 |
| element_5 | power of a single lens | surfaces 10 and 11 | 0.0058514 | 1/mm | 1.2e-05 | printed | Table 11 |
| element_6 | power of a single lens | surfaces 12 and 13 | -0.0003991 | 1/mm | 8e-07 | printed | Table 11 |
| element_7 | power of a single lens | surfaces 14 and 15 | 0.0039502 | 1/mm | 7.9e-06 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the conic constants for the surfaces 2, 12, 14, copied from another example. The
  marks in the table show that they belong to the surfaces 2, 13, 15.
- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: 0.0132687.
- Surface 15 is a Fresnel lens: the surface is flat, and its fine rings are tilted like the curve
  given by the radius and K and the aspheric terms of this row. A calculation takes the plane for
  the place where a ray hits, and the curve for the slope.
- The object is the screen, 765.653 mm in front of surface 1. Its half height is printed as 792.5
  mm, that of the picture is 190.2 mm (a panel in a rear projection monitor).
- Printed stop diameter: 50.073.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
