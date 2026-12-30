# Compact wide projection lens for a liquid crystal panel, 167-175 mm, F/4, table 2

- lens: US6324014B1/table-2
- source: US6324014B1
- example: Table 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere, conic, ideal lens
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 3048
- wavelength_um: 0.5461
- reading: AI

## Description

A wide lens for a compact projector with a large liquid crystal panel. A strong negative aspheric
lens in front corrects the distortion. By Corning Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the e line (546.1
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Aperture: see the table.
- Field: object heights up to 1524. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d13 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 175.49 | 4 | -0.1818 | 900.01 | 869 | 57.578 | 34.327 | 207.009 | 12.493 |
| 2 | 167.37 | 4 | -0.1037 | 1553.1 | 1524 | 54.7 | 35.479 | 193.765 | 12.492 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 27156.6506 | 8 | ACRYLIC |  |
| 2 | conic | 61.4019 | 54.48984 | air |  |
| 3 | even asphere | 83.564 | 18 | ACRYLIC |  |
| 4 | sphere | 592.197 | d4 | air |  |
| 5 | even asphere | 106.4909 | 13 | ACRYLIC |  |
| 6 | even asphere | -612.1763 | 18.45447 | air |  |
| 7 | sphere | infinity | 16 | air | stop |
| 8 | even asphere | -79.7997 | 6 | STYRENE |  |
| 9 | conic | 277.3432 | 0.75 | air |  |
| 10 | sphere | 230.4632 | 21 | SK5 |  |
| 11 | sphere | -74.6603 | 0.5 | air |  |
| 12 | even asphere | -104.7869 | 10 | ACRYLIC |  |
| 13 | even asphere | -175.5202 | d13 | air |  |
| 14 | sphere | infinity | 2 | ACRYLIC |  |
| 15 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 16 | ideal lens | infinity | d16 | air | focal length 294.01 |

Index at 546.1 nm: ACRYLIC 1.49228, STYRENE 1.59495, SK5 1.59142.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3908E-07 | -3.4397E-11 | 2.4621E-15 | 1.2648E-19 | -4.0977E-23 | 2.2303E-27 |
| 2 | -0.29168 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | -3.8129E-07 | 3.9533E-12 | -8.4237E-15 | 2.2693E-18 | 3.7384E-22 | -3.6138E-26 |
| 5 | 0 | 9.8098E-07 | 2.6109E-10 | 2.0807E-14 | 4.2367E-17 | 1.6288E-20 | -2.4869E-23 |
| 6 | 0 | 5.9783E-07 | 1.3543E-12 | 1.7372E-13 | -4.5067E-17 | -4.4564E-20 | -3.1331E-25 |
| 8 | 0 | -1.3838E-06 | 1.5573E-11 | -5.1429E-13 | -6.814E-17 | 2.9291E-19 | -2.4056E-22 |
| 9 | -97.917 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 2.0475E-07 | 4.6005E-11 | 4.2151E-14 | -7.1866E-19 | -5.4839E-21 | 1.0257E-24 |
| 13 | 0 | 3.5125E-07 | 7.9683E-11 | 9.2083E-15 | -3.2327E-18 | 1.6141E-22 | 8.8822E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 175.49 | mm | 0.702 | printed | table |
| magnification_1 | magnification | position 1 | -0.1818 |  | 0.0007272 | printed | table |
| f_2 | focal length | position 2 | 167.37 | mm | 0.669 | printed | table |
| magnification_2 | magnification | position 2 | -0.1037 |  | 0.0004148 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.00 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49228)
  follows from the printed powers of the single lenses.
- The last lens is a Fresnel lens in front of the panel, 2 mm thick. The patent prints it as if it
  were a smooth lens (radius -145.176, conic constant -1). A Fresnel lens has the power of such a
  lens but is flat, so here a flat plate and an ideal lens with its printed focal length stand for
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
