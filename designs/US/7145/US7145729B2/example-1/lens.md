# Wide projection lens with room for a folding mirror, 6.741 mm F/2, example 1

- lens: US7145729B2/example-1
- source: US7145729B2
- example: Example 1, Table 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.74119
- f_number: 2.0
- magnification: -0.0104
- object_field_mm: 1428.68
- wavelength_um: 0.5461
- reading: AI

## Description

A very wide lens for flat televisions that project from behind, by 3M. The long space in its middle
holds a mirror that folds the light, and the light at the display is telecentric. The two lenses in
front are plastic aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 619.126 from surface 1.
- Stop: surface 9, diameter 14.75.
- Aperture: 14.75 mm diameter at the stop.
- Field: object heights up to 714.34.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 447.5631 | 6.5 | ACRYLIC | asphere |
| 2 | 18.9921 | 24.42521 | air | asphere |
| 3 | -98.796 | 5 | ACRYLIC | asphere |
| 4 | 25.7576 | 18.2015 | air | asphere |
| 5 | -238.2862 | 2.8 | S-PHM52 |  |
| 6 | 46.197 | 10 | S-LAH60 |  |
| 7 | -66.8182 | 29.35394 | air |  |
| 8 | infinity | 30 | air |  |
| 9 | infinity | 4.81498 | air | stop |
| 10 | infinity | 5.7 | air |  |
| 11 | 748.1551 | 6.8 | S-FPL51 |  |
| 12 | -14.4385 | 1.2 | S-LAH65 |  |
| 13 | 410.3233 | 0.2 | air |  |
| 14 | 52.548 | 6.8 | S-BSM28 |  |
| 15 | -26.1804 | 0.2 | air |  |
| 16 | -3176.878 | 1.2 | S-LAH65 |  |
| 17 | 19.7141 | 9 | S-FPL51 |  |
| 18 | -45.6452 | 0.2 | air |  |
| 19 | 27.0537 | 6.5 | S-NSL3 |  |
| 20 | -105.1618 | 4 | air |  |
| 21 | infinity | 30.5 | BK7 |  |
| 22 | infinity | 4 | air |  |
| 23 | infinity | 3 | S-FSL5 |  |
| 24 | infinity | 0.43488 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, S-PHM52 1.62033, S-LAH60 1.83932,
S-FPL51 1.49845, S-LAH65 1.80811, S-BSM28 1.62067, S-NSL3 1.52033, BK7 1.51872, S-FSL5 1.48915. All
names but ACRYLIC are glasses of Ohara or Schott; their indices are from the catalog and agree with
the printed powers of the single lenses. The index of the plastic is calculated from the printed
powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.1969E-06 | 2.9936E-11 | -2.6514E-15 | -2.0313E-17 | -5.2891E-20 | 2.9129E-23 |
| 2 | -1 | 3.5159E-07 | 2.7713E-09 | 1.9561E-11 | 6.0035E-15 | -1.2653E-17 | -1.1696E-20 |
| 3 | -1 | -7.51E-06 | 8.6419E-09 | 1.4519E-11 | -2.3027E-14 | -2.9317E-17 | 3.9803E-20 |
| 4 | -1 | 8.6601E-06 | -2.9508E-08 | 1.1144E-10 | 3.5937E-14 | -5.556E-16 | 4.6766E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.74119 | mm | 0.027 | printed | Table 1 |
| magnification | magnification |  | -0.0104 |  | 0.0001 | printed | Table 1 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.024771 | 1/mm | 5e-05 | printed | Table 1 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.024489 | 1/mm | 4.9e-05 | printed | Table 1 |
| element_3 | power of a single lens | surfaces 5 and 6 | -0.016092 | 1/mm | 3.2e-05 | printed | Table 1 |
| element_4 | power of a single lens | surfaces 6 and 7 | 0.029489 | 1/mm | 5.9e-05 | printed | Table 1 |
| element_5 | power of a single lens | surfaces 11 and 12 | 0.035084 | 1/mm | 7e-05 | printed | Table 1 |
| element_6 | power of a single lens | surfaces 12 and 13 | -0.058011 | 1/mm | 0.00012 | printed | Table 1 |
| element_7 | power of a single lens | surfaces 14 and 15 | 0.034344 | 1/mm | 6.9e-05 | printed | Table 1 |
| element_8 | power of a single lens | surfaces 16 and 17 | -0.041253 | 1/mm | 8.3e-05 | printed | Table 1 |
| element_9 | power of a single lens | surfaces 17 and 18 | 0.034546 | 1/mm | 6.9e-05 | printed | Table 1 |
| element_10 | power of a single lens | surfaces 19 and 20 | 0.023774 | 1/mm | 4.8e-05 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen, 619.126 mm in front of surface 1. Its half diagonal is printed as 714.34
  mm; that of the display is 7.43 mm.
- Printed stop diameter: 14.75.
- The printed last distance is the best focus with the full aperture, not the paraxial image. The
  patent also prints a focal shift of -0.02285.
- The wide space in front of the stop is made for a mirror that folds the lens. The mirror is not in
  the table.
- The flat plates at the end are prisms and windows in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
