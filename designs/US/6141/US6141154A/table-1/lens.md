# Color corrected projection lens for flight simulators, 106 mm, F/0.99, table 1

- lens: US6141154A/table-1
- source: US6141154A
- example: Table 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 5328
- wavelength_um: 0.5461
- reading: AI

## Description

A very bright and wide lens that throws the picture of a cathode ray tube on the screen of a flight
simulator, about 4 m away. It is coupled to the tube by a liquid, is corrected for color, and is
focused with one space between its groups. By U.S. Precision Lens.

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
- Field: object heights up to 2664. The largest one of each position is in the table.
- Image: surface 25, sphere with the radius 3657.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d9 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 105.815 | 0.99 | -0.027 | 3876.02 | 2664 | 207.93 | 29.3 | 2.52 |
| 2 | 105.858 | 0.99 | -0.032 | 3264.13 | 2345 | 209.05 | 30.3 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2901.186 | 15 | ACRYLIC | asphere |
| 2 | 209.1157 | 60.46 | air | asphere |
| 3 | -296.4704 | 13 | FC5 |  |
| 4 | 296.4704 | 10 | air |  |
| 5 | 392.6675 | 16 | ACRYLIC | asphere |
| 6 | 540.9802 | 67.72 | air | asphere |
| 7 | infinity | 1.91 | air | stop |
| 8 | 3148.5892 | 41 | BACD18 |  |
| 9 | -189.1711 | d9 | air |  |
| 10 | 287.1786 | 42.5 | BACD18 |  |
| 11 | -473.3888 | 0.39 | air |  |
| 12 | 233.4301 | 44 | BACD5 |  |
| 13 | -400.1245 | 0.05 | air |  |
| 14 | -398.702 | 9 | FD6 |  |
| 15 | 135.889 | 53.87 | BSC7 |  |
| 16 | -287.2871 | 11.2 | air |  |
| 17 | -408.5138 | 17.5 | ACRYLIC | asphere |
| 18 | -233.0149 | 64.47 | air | asphere |
| 19 | -119.5886 | 6.79 | ACRYLIC | asphere |
| 20 | -29999.9997 | d20 | air |  |
| 21 | infinity | 7 | BAC1 |  |
| 22 | infinity | 4.3 | 1.42/55 |  |
| 23 | infinity | 7 | 1.539/57 |  |
| 24 | infinity | 0 | air |  |
| 25 | 3657 |  |  | image |

Index at 546.1 nm: ACRYLIC 1.49354, FC5 1.48914, BACD18 1.64129, BACD5 1.59142, FD6 1.81272, BSC7
1.51872, BAC1 1.57487.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5357E-07 | -1.147E-11 | 5.4733E-16 | 1.808E-20 | -2.4692E-24 | 7.0415E-29 |
| 2 | 4 | 1.0916E-07 | -9.1896E-12 | -4.4716E-16 | 7.339E-20 | 4.1308E-24 | -6.1243E-28 |
| 5 | -25 | -5.5549E-08 | -2.0289E-11 | 1.1519E-15 | 2.4383E-19 | -1.9504E-23 | 1.3099E-27 |
| 6 | 0 | 6.95E-08 | -1.1849E-11 | 1.1142E-15 | 1.066E-19 | -3.1801E-24 | -3.9466E-28 |
| 17 | 0 | -8.0884E-08 | -1.2768E-11 | -5.591E-16 | -1.8983E-20 | 4.4793E-24 | 5.0401E-28 |
| 18 | -6.1068 | -5.2904E-08 | -1.2418E-11 | -9.2265E-16 | 6.0394E-20 | 5.7518E-24 | -9.2069E-29 |
| 19 | 0 | 7.6271E-08 | 4.458E-11 | -3.4805E-14 | 9.6328E-18 | -1.1505E-21 | 5.2675E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 105.815 | mm | 0.423 | printed | table |
| magnification_1 | magnification | position 1 | -0.027 |  | 0.000108 | printed | table |
| f_2 | focal length | position 2 | 105.858 | mm | 0.423 | printed | table |
| magnification_2 | magnification | position 2 | -0.032 |  | 0.000128 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. All numbers are printed by the patent: distance and height of the
  object, the size of the stop and the distance of the picture.
- The picture is put at the printed distance, which is not the paraxial focus but the best place for
  the whole picture. The paraxial focus is 0.27 mm behind it.
- The index of each named glass was checked with the powers of the single lenses that the patent
  prints. The conic constants, aspheric terms and stop were checked with rays on the axis and at the
  edge of the picture.
- The patent does not print the index of the plastics and of most glasses. That of ACRYLIC (1.49354)
  follows from the printed powers of the single lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
