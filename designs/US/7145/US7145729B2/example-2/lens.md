# Wide projection lens with room for a folding mirror, 10.24 mm F/2.39, example 2

- lens: US7145729B2/example-2
- source: US7145729B2
- example: Example 2, Table 2, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.2394
- f_number: 2.39
- magnification: -0.0144
- object_field_mm: 1479.3
- wavelength_um: 0.55
- reading: AI

## Description

A very wide lens for flat televisions that project from behind, by 3M. The long space in its middle
holds a mirror that folds the light, and the light at the display is telecentric. The two lenses in
front are plastic aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 678.85 from surface 1.
- Stop: surface 9, diameter 16.167.
- Aperture: 16.167 mm diameter at the stop.
- Field: object heights up to 739.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.4304 | 5 | ACRYLIC | asphere |
| 2 | 18.5443 | 24.93 | air | asphere |
| 3 | -130.7688 | 6 | ACRYLIC | asphere |
| 4 | 38.0111 | 39.84 | air | asphere |
| 5 | 160.122 | 12.2 | S-LAM55 |  |
| 6 | -40.998 | 3.1 | S-TIH13 |  |
| 7 | -75.739 | 26.89 | air |  |
| 8 | infinity | 23.8 | air |  |
| 9 | infinity | 6 | air | stop |
| 10 | infinity | 16.71 | air |  |
| 11 | -143.472 | 8.2 | S-FPL51 |  |
| 12 | -17.197 | 1.59 | S-LAH64 |  |
| 13 | -39.448 | 2.5 | air |  |
| 14 | 40.186 | 8 | S-PHM52 |  |
| 15 | -75.719 | 0.3 | air |  |
| 16 | 68.618 | 1.84 | S-LAH52 |  |
| 17 | 18.246 | 12.5 | S-FPL51 |  |
| 18 | -59.637 | 3.942 | air |  |
| 19 | infinity | 25 | S-BSL7 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 3 | S-FSL5 |  |
| 22 | infinity | 0.483 | air |  |
| 23 | infinity | 0.00073 | air |  |

The patent prints only names. Index at 550 nm: ACRYLIC 1.49357, S-LAM55 1.76603, S-TIH13 1.74639,
S-FPL51 1.49830, S-LAH64 1.79155, S-PHM52 1.62008, S-LAH52 1.80354, S-BSL7 1.51805, S-FSL5 1.48898.
All names but ACRYLIC are glasses of Ohara or Schott; their indices are from the catalog and agree
with the printed powers of the single lenses. The index of the plastic is calculated from the
printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6442E-06 | 2.2304E-10 | -6.6167E-13 | 1.7362E-16 | 1.34E-19 | -3.9567E-23 |
| 2 | -0.6 | -5.0929E-06 | -1.2402E-08 | 2.1502E-11 | -1.3932E-14 | -9.7603E-17 | 9.3406E-20 |
| 3 | -112.6 | -1.8351E-05 | 9.1143E-09 | 1.7214E-11 | -8.5963E-15 | -1.3592E-17 | 8.3751E-21 |
| 4 | -0.4 | -3.9702E-06 | 6.542E-09 | 2.3357E-11 | 4.2269E-14 | -8.6816E-17 | 4.1483E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.2394 | mm | 0.041 | printed | Table 2 |
| magnification | magnification |  | -0.0144 |  | 0.0001 | printed | Table 2 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.024777 | 1/mm | 5e-05 | printed | Table 2 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.016956 | 1/mm | 3.4e-05 | printed | Table 2 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.022851 | 1/mm | 4.6e-05 | printed | Table 2 |
| element_4 | power of a single lens | surfaces 6 and 7 | -0.0080323 | 1/mm | 1.6e-05 | printed | Table 2 |
| element_5 | power of a single lens | surfaces 11 and 12 | 0.026054 | 1/mm | 5.2e-05 | printed | Table 2 |
| element_6 | power of a single lens | surfaces 12 and 13 | -0.025143 | 1/mm | 5e-05 | printed | Table 2 |
| element_7 | power of a single lens | surfaces 14 and 15 | 0.022996 | 1/mm | 4.6e-05 | printed | Table 2 |
| element_8 | power of a single lens | surfaces 16 and 17 | -0.031803 | 1/mm | 6.4e-05 | printed | Table 2 |
| element_9 | power of a single lens | surfaces 17 and 18 | 0.033762 | 1/mm | 6.8e-05 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen, 678.85 mm in front of surface 1. Its half diagonal is printed as 739.65
  mm; that of the display is 10.7 mm.
- Printed stop diameter: 16.167.
- The printed last distance is the best focus with the full aperture, not the paraxial image. The
  patent also prints a focal shift of -0.04300.
- The wide space in front of the stop is made for a mirror that folds the lens. The mirror is not in
  the table.
- The flat plates at the end are prisms and windows in front of the display.
- The printed powers show that this example was calculated at 550 nm, the others at 546.1 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
