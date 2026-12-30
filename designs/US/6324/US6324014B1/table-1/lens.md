# Compact wide projection lens for a liquid crystal panel, 170-179 mm, F/4, table 1

- lens: US6324014B1/table-1
- source: US6324014B1
- example: Table 1, in text.md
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
- Stop: surface 5.
- Aperture: see the table.
- Field: object heights up to 1524. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d4 | d13 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 178.81 | 4 | -0.1818 | 900.14 | 869 | 73.024 | 25.031 | 227.354 | 12.573 |
| 2 | 170.48 | 4 | -0.1037 | 1565.2 | 1524 | 69.24 | 26.294 | 213.849 | 12.566 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 194.8286 | 8 | ACRYLIC |  |
| 2 | conic | 60.4976 | 109.7566 | air |  |
| 3 | sphere | 75.1853 | 10 | LLF1 |  |
| 4 | sphere | 136.8907 | d4 | air |  |
| 5 | sphere | infinity | 0 | air | stop |
| 6 | sphere | 129.086 | 12 | SK18 |  |
| 7 | sphere | -344.4271 | 21.99035 | air |  |
| 8 | sphere | -108.0986 | 5 | SF10 |  |
| 9 | sphere | 205.3792 | 1 | air |  |
| 10 | sphere | 201.2503 | 10 | SK18 |  |
| 11 | sphere | infinity | 1.96305 | air |  |
| 12 | even asphere | -394.4647 | 10 | ACRYLIC |  |
| 13 | even asphere | -100 | d13 | air |  |
| 14 | sphere | infinity | 2 | ACRYLIC |  |
| 15 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 16 | ideal lens | infinity | d16 | air | focal length 294.01 |

Index at 546.1 nm: ACRYLIC 1.49228, LLF1 1.55099, SK18 1.64128, SF10 1.73430.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.0946E-08 | 2.5026E-12 | -4.2474E-16 | 5.0369E-20 | -4.4208E-24 | 1.6693E-28 |
| 2 | -0.41664 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 6.0712E-08 | 2.0076E-10 | 7.2384E-14 | -7.5148E-17 | 5.4549E-20 | -1.6468E-23 |
| 13 | 0 | 5.5349E-07 | 3.8742E-10 | -1.5666E-14 | 1.3171E-17 | 1.3083E-20 | -9.0221E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 178.81 | mm | 0.715 | printed | table |
| magnification_1 | magnification | position 1 | -0.1818 |  | 0.0007272 | printed | table |
| f_2 | focal length | position 2 | 170.48 | mm | 0.682 | printed | table |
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
