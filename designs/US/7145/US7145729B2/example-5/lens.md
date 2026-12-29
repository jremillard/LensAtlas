# Wide projection lens with room for a folding mirror, 10.08 mm F/2.39, example 5

- lens: US7145729B2/example-5
- source: US7145729B2
- example: Example 5, Table 5, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.0787
- f_number: 2.39
- magnification: -0.0127
- object_field_mm: 1690.6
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

- Object at a distance of 757.659 from surface 1.
- Stop: surface 8, diameter 16.117.
- Aperture: 16.117 mm diameter at the stop.
- Field: object heights up to 845.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.2403 | 4.67 | ACRYLIC | asphere |
| 2 | 21.0583 | 27.64496 | air | asphere |
| 3 | -683.1154 | 4 | ACRYLIC | asphere |
| 4 | 22.0582 | 43.41221 | air | asphere |
| 5 | 283.8626 | 8 | S-LAM54 |  |
| 6 | -69.0131 | 33.34872 | air |  |
| 7 | infinity | 24.363 | air |  |
| 8 | infinity | 6 | air | stop |
| 9 | infinity | 15.43399 | air |  |
| 10 | -225.2536 | 8.6 | S-FPL51 |  |
| 11 | -17.746 | 1.4 | S-LAH64 |  |
| 12 | -42.0341 | 3.67465 | air |  |
| 13 | 47.7023 | 8.5 | S-FPL51 |  |
| 14 | -50.3413 | 0.3 | air |  |
| 15 | 51 | 1.7 | S-LAH64 |  |
| 16 | 19.1644 | 12 | S-FPL51 |  |
| 17 | -79.236 | 3.73 | air |  |
| 18 | infinity | 25 | S-BSL7 |  |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 3 | FSL3 |  |
| 21 | infinity | 5.77146 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, S-LAM54 1.76076, S-FPL51 1.49845,
S-LAH64 1.79196, S-BSL7 1.51825, FSL3 1.46618. All names but ACRYLIC are glasses of Ohara or Schott;
their indices are from the catalog and agree with the printed powers of the single lenses. The index
of the plastic is calculated from the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6329E-07 | 8.8081E-10 | -5.7917E-13 | -9.2387E-17 | 1.4153E-19 | -2.7383E-23 |
| 2 | -0.6 | 1.7372E-06 | -1.4922E-09 | 6.9657E-12 | 4.7138E-15 | -1.014E-17 | -1.2935E-20 |
| 3 | -112.6 | -4.9706E-06 | -2.3089E-09 | 4.129E-12 | 6.3611E-15 | -8.5788E-18 | 4.9547E-22 |
| 4 | -0.4 | -9.5107E-06 | -1.1104E-08 | -2.1062E-12 | 2.8865E-14 | 3.7704E-17 | -1.079E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.0787 | mm | 0.0403 | printed | Table 5 |
| magnification | magnification |  | -0.0127 |  | 0.0001 | printed | Table 5 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.01676 | 1/mm | 3.4e-05 | printed | Table 5 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.023151 | 1/mm | 4.6e-05 | printed | Table 5 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.013569 | 1/mm | 2.7e-05 | printed | Table 5 |
| element_4 | power of a single lens | surfaces 10 and 11 | 0.026232 | 1/mm | 5.2e-05 | printed | Table 5 |
| element_5 | power of a single lens | surfaces 11 and 12 | -0.02513 | 1/mm | 5e-05 | printed | Table 5 |
| element_6 | power of a single lens | surfaces 13 and 14 | 0.019764 | 1/mm | 4e-05 | printed | Table 5 |
| element_7 | power of a single lens | surfaces 15 and 16 | -0.025187 | 1/mm | 5e-05 | printed | Table 5 |
| element_8 | power of a single lens | surfaces 16 and 17 | 0.03099 | 1/mm | 6.2e-05 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen, 757.659 mm in front of surface 1. Its half diagonal is printed as 845.3
  mm; that of the display is 10.7 mm.
- Printed stop diameter: 16.117.
- The printed last distance is the best focus with the full aperture, not the paraxial image. The
  patent also prints a focal shift of -0.01713.
- The wide space in front of the stop is made for a mirror that folds the lens. The mirror is not in
  the table.
- The flat plates at the end are prisms and windows in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
