# Wide projection lens with room for a folding mirror, 10.44 mm F/2, example 3

- lens: US7145729B2/example-3
- source: US7145729B2
- example: Example 3, Table 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.44
- f_number: 2.0
- magnification: -0.0152
- object_field_mm: 1483.62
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

- Object at a distance of 652.936 from surface 1.
- Stop: surface 9, diameter 20.322.
- Aperture: 20.322 mm diameter at the stop.
- Field: object heights up to 741.81.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.1257 | 5 | ACRYLIC | asphere |
| 2 | 20.9729 | 25.17902 | air | asphere |
| 3 | -487.0656 | 7 | ACRYLIC | asphere |
| 4 | 24.7445 | 36.49893 | air | asphere |
| 5 | 312.8584 | 17 | S-BAH28 |  |
| 6 | -31.9325 | 3 | S-TIH10 |  |
| 7 | -58.8083 | 25.92929 | air |  |
| 8 | infinity | 24 | air |  |
| 9 | infinity | 8.5 | air | stop |
| 10 | infinity | 15.55149 | air |  |
| 11 | -180 | 4 | S-FPL51 |  |
| 12 | -68.8387 | 0.82098 | air |  |
| 13 | -160 | 8.8 | S-FPL51 |  |
| 14 | -21.5804 | 1.4 | S-LAH55 |  |
| 15 | -56.2356 | 0.3 | air |  |
| 16 | 45.2733 | 9 | S-BSM16 |  |
| 17 | -91.0958 | 0.3 | air |  |
| 18 | 56 | 1.7 | S-LAH55 |  |
| 19 | 20.3047 | 13.5 | S-FPL51 |  |
| 20 | -69.6734 | 3.5 | air |  |
| 21 | infinity | 1.5 | S-BSL7 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 25 | S-BAL35 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 1.5 | S-BSL7 |  |
| 26 | infinity | 2.55 | air |  |
| 27 | infinity | 0.7 | S-BSL7 |  |
| 28 | infinity | 0.48081 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, S-BAH28 1.72793, S-TIH10 1.73429,
S-FPL51 1.49845, S-LAH55 1.83945, S-BSM16 1.62286, S-BSL7 1.51825, S-BAL35 1.59143. All names but
ACRYLIC are glasses of Ohara or Schott; their indices are from the catalog and agree with the
printed powers of the single lenses. The index of the plastic is calculated from the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.1118E-06 | 7.0652E-10 | -3.8482E-13 | -1.364E-16 | 6.7221E-20 | 1.2999E-23 |
| 2 | -0.6 | -2.1782E-06 | -2.2941E-09 | 7.549E-12 | 7.2025E-15 | -1.4488E-17 | -2.032E-20 |
| 3 | -112.6 | -8.0401E-06 | 3.8691E-09 | 3.2911E-12 | -6.4601E-15 | -1.6056E-17 | 1.6963E-20 |
| 4 | -0.4 | -3.7959E-06 | 6.5386E-09 | -2.1568E-11 | 3.2886E-14 | 6.253E-18 | -6.8868E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.44 | mm | 0.0418 | printed | Table 3 |
| magnification | magnification |  | -0.0152 |  | 0.0001 | printed | Table 3 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.020318 | 1/mm | 4.1e-05 | printed | Table 3 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.021064 | 1/mm | 4.2e-05 | printed | Table 3 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.024601 | 1/mm | 4.9e-05 | printed | Table 3 |
| element_4 | power of a single lens | surfaces 6 and 7 | -0.010012 | 1/mm | 2e-05 | printed | Table 3 |
| element_5 | power of a single lens | surfaces 11 and 12 | 0.0045252 | 1/mm | 9.1e-06 | printed | Table 3 |
| element_6 | power of a single lens | surfaces 13 and 14 | 0.020405 | 1/mm | 4.1e-05 | printed | Table 3 |
| element_7 | power of a single lens | surfaces 14 and 15 | -0.023529 | 1/mm | 4.7e-05 | printed | Table 3 |
| element_8 | power of a single lens | surfaces 16 and 17 | 0.020074 | 1/mm | 4e-05 | printed | Table 3 |
| element_9 | power of a single lens | surfaces 18 and 19 | -0.02578 | 1/mm | 5.2e-05 | printed | Table 3 |
| element_10 | power of a single lens | surfaces 19 and 20 | 0.030121 | 1/mm | 6e-05 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen, 652.936 mm in front of surface 1. Its half diagonal is printed as 741.81
  mm; that of the display is 11.3 mm.
- Printed stop diameter: 20.322.
- The printed last distance is the best focus with the full aperture, not the paraxial image. The
  patent also prints a focal shift of -0.04000.
- The wide space in front of the stop is made for a mirror that folds the lens. The mirror is not in
  the table.
- The flat plates at the end are prisms and windows in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
