# Projection lens for a rear projection monitor, 163.2 mm F/6, example 13

- lens: US7002753B2/example-13
- source: US7002753B2
- example: Example 13, Table 13, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 163.161
- f_number: 6.0
- magnification: -0.24
- object_field_mm: 1585.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for monitors that project from behind with a big liquid crystal panel, by 3M. It has a wide
field and room for a mirror behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 706.944 from surface 1.
- Stop: surface 6, diameter 53.758.
- Aperture: 53.758 mm diameter at the stop.
- Field: object heights up to 792.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.8559 | 6.5 | ACRYLIC | asphere |
| 2 | 61.9957 | 32.69871 | air | asphere |
| 3 | -232.7231 | 6.5 | STYRENE | asphere |
| 4 | -1219.194 | 65.91736 | air | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | -4.60426 | air | stop |
| 7 | 155.9761 | 9 | S-BAH27 |  |
| 8 | -122.0741 | 34.99076 | air |  |
| 9 | -142.6875 | 4 | S-TIH6 |  |
| 10 | 141.5064 | 17 | S-NSL3 |  |
| 11 | -99.2354 | 39.73209 | air |  |
| 12 | -90.2215 | 7 | ACRYLIC | asphere |
| 13 | -91.3133 | 212.5028 | air | asphere |
| 14 | infinity | 1.8 | N-BK7 |  |
| 15 | infinity | -0.00446 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, STYRENE 1.59495, S-BAH27 1.70557,
S-TIH6 1.81264, S-NSL3 1.52033, N-BK7 1.51872. S- names are glasses of Ohara, N-BK7 is a Schott
glass, LAM7 the older form of S-LAM7. The indices of the plastics are calculated from the printed
powers of the single lenses; those of the glasses are from the catalog and agree with the printed
powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.5292E-07 | -1.0822E-11 | 3.1396E-15 | 2.6125E-19 | -4.4832E-23 | 2.6736E-26 |
| 2 | -0.039547 | 1.2381E-08 | -1.0729E-10 | -4.3022E-15 | -7.6653E-18 | -2.0628E-21 | -2.1674E-25 |
| 3 | 0 | 3.7175E-08 | 3.628E-11 | 1.0846E-14 | -1.3064E-18 | -9.3105E-22 | 1.0194E-25 |
| 4 | 0 | 8.4733E-07 | 2.2237E-10 | 1.423E-14 | 2.0669E-17 | -4.0827E-21 | 5.9725E-24 |
| 12 | 0 | -1.7267E-06 | -3.2354E-10 | -1.0572E-14 | 7.7361E-18 | 5.4075E-21 | -2.6863E-24 |
| 13 | -0.72657 | -1.3451E-06 | -1.6095E-10 | 3.5545E-15 | 1.371E-17 | 1.8256E-21 | -4.8751E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 163.161 | mm | 0.653 | printed | Table 13 |
| magnification | magnification |  | -0.24 |  | 0.0005 | printed | Table 13 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.0050759 | 1/mm | 1e-05 | printed | Table 13 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.0020634 | 1/mm | 4.1e-06 | printed | Table 13 |
| element_3 | power of a single lens | surfaces 7 and 8 | 0.010165 | 1/mm | 2e-05 | printed | Table 13 |
| element_4 | power of a single lens | surfaces 9 and 10 | -0.01151 | 1/mm | 2.3e-05 | printed | Table 13 |
| element_5 | power of a single lens | surfaces 10 and 11 | 0.0087048 | 1/mm | 1.7e-05 | printed | Table 13 |
| element_6 | power of a single lens | surfaces 12 and 13 | 7.3247e-05 | 1/mm | 2e-07 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed image distance is the best focus with the full aperture. The paraxial image lies up to
  1.3 mm away from it.
- Image distance printed under the table: -0.00445997.
- The object is the screen, 706.944 mm in front of surface 1. Its half height is printed as 792.5
  mm, that of the picture is 190.2 mm (a panel in a rear projection monitor).
- Printed stop diameter: 53.758.
- The clear apertures of the patent are diameters; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
