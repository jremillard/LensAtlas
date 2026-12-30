# Compact wide projection lens for a liquid crystal panel, 202-203 mm, F/4.02, table 3

- lens: US6324014B1/table-3
- source: US6324014B1
- example: Table 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, ideal lens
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

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d2 | d11 | d14 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 203.28 | 4.02 | -0.1805 | 1057.8 | 900.58 | 54.392 | 41.972 | 223.883 | 9.996 |
| 2 | 201.65 | 4.02 | -0.1066 | 1827.7 | 1524 | 53.125 | 38.104 | 217.39 | 9.996 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 773.3177 | 8 | ACRYLIC |  |
| 2 | even asphere | 68.8038 | d2 | air |  |
| 3 | even asphere | 57.5756 | 20 | ACRYLIC |  |
| 4 | even asphere | 43000.3193 | 33.11847 | air |  |
| 5 | sphere | infinity | 18 | air | stop |
| 6 | even asphere | -51.0808 | 8 | STYRENE |  |
| 7 | sphere | 20188.0991 | 0.75 | air |  |
| 8 | sphere | 399.4017 | 20 | SK18 |  |
| 9 | sphere | -62.2385 | 0.5 | air |  |
| 10 | sphere | -144.3189 | 10 | ACRYLIC |  |
| 11 | even asphere | -162.3311 | d11 | air |  |
| 12 | sphere | infinity | 2 | ACRYLIC |  |
| 13 | sphere | infinity | 0 | air | flat back of the Fresnel lens |
| 14 | ideal lens | infinity | d14 | air | focal length 294.01 |

Index at 546.1 nm: ACRYLIC 1.49354, STYRENE 1.59495, SK18 1.64128.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.8065E-08 | -9.5802E-12 | 3.4911E-15 | -3.8405E-19 | -1.133E-22 | 1.8634E-26 |
| 2 | 0 | -1.1685E-07 | -1.3373E-10 | 5.3413E-14 | -6.7212E-18 | -5.203E-21 | 9.4262E-25 |
| 3 | 0 | 6.3109E-09 | -9.3902E-12 | 6.7268E-14 | -8.4753E-18 | -1.4957E-20 | 5.9849E-24 |
| 4 | 0 | 2.9658E-07 | 8.8683E-11 | -2.7028E-14 | -1.8565E-17 | 1.6503E-20 | -3.2817E-24 |
| 6 | 0 | -7.592E-07 | 3.093E-10 | -1.9499E-12 | 7.5804E-16 | 1.3124E-18 | -1.2617E-21 |
| 11 | 0 | 2.09E-07 | 4.866E-11 | 2.4565E-14 | -1.591E-17 | 5.0824E-21 | -5.0813E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203.28 | mm | 0.813 | printed | table |
| magnification_1 | magnification | position 1 | -0.1805 |  | 0.000722 | printed | table |
| f_2 | focal length | position 2 | 201.65 | mm | 0.807 | printed | table |
| magnification_2 | magnification | position 2 | -0.1066 |  | 0.0004264 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The patent prints the shift between the two, and it follows from the table
  within 0.14 mm.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The last lens is a Fresnel lens in front of the panel, 2 mm thick. The patent prints it as if it
  were a smooth lens (radius -145.176, conic constant -1). A Fresnel lens has the power of such a
  lens but is flat, so here a flat plate and an ideal lens with its printed focal length stand for
  it.
- The table was read by an AI from the text of the patent and traced before it was taken.
