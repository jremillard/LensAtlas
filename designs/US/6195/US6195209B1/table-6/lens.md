# Projection lens with small lateral color for a small panel, 31.5-39.6 mm, F/2.83-3.1, table 6

- lens: US6195209B1/table-6
- source: US6195209B1
- example: Table 6, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- object_field_mm: 7744
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for projecting a small panel (liquid crystal or micromirrors) through a thick prism. The
light at the panel is telecentric. Glasses of unusual dispersion make the pictures of all colors
equally large. By U.S. Precision Lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name, or as index / Abbe number. The index is that at the d line (587.6
  nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Field: object heights up to 3872. The largest one of each position is in the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | object height | stop diameter | d6 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 31.529 | 2.83 | -0.0043 | 7299.7 | 3872 | 16.693 | 15.384 | 23.057 | 0.821 |
| 2 | 39.572 | 3.1 | -0.0054 | 7297.7 | 3083 | 16.548 | 3.56 | 35.282 | 0.838 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.1466 | 4 | ACRYLIC | asphere |
| 2 | 26.9064 | 9.56217 | air | asphere |
| 3 | -114.9651 | 4.5 | S-LAH51 |  |
| 4 | -43.7399 | 2.5 | S-FPL51 |  |
| 5 | 39.0015 | 3 | air |  |
| 6 | infinity | d6 | air |  |
| 7 | 200.0861 | 2 | S-TIH11 |  |
| 8 | 36.6439 | 5 | S-LAH60 |  |
| 9 | -120.4751 | 0.5 | air |  |
| 10 | 17.7399 | 5 | ACRYLIC | asphere |
| 11 | 16.1139 | 9.31913 | air | asphere |
| 12 | infinity | 18.2044 | air | stop |
| 13 | -16.4549 | 5 | ACRYLIC | asphere |
| 14 | -19.8793 | 0.5 | air | asphere |
| 15 | 99.1823 | 8.5 | S-LAL14 |  |
| 16 | -29.375 | 2 | S-TIH10 |  |
| 17 | -55.2706 | d19 | air |  |
| 18 | -62.8452 | 2.5 | S-TIH10 |  |
| 19 | 93.0148 | 5 | S-LAL8 |  |
| 20 | -1264.5589 | 0.5 | air |  |
| 21 | 35.6906 | 10 | ACRYLIC | asphere |
| 22 | -97.5062 | 7 | air | asphere |
| 23 | infinity | 25 | BSC7 |  |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 2.74 | SIO2 |  |
| 26 | infinity | d26 | air |  |

Index at 587.6 nm: ACRYLIC 1.49174, S-LAH51 1.78590, S-FPL51 1.49700, S-TIH11 1.78472, S-LAH60
1.83400, S-LAL14 1.69680, S-TIH10 1.72825, S-LAL8 1.71300, BSC7 1.51680, SIO2 1.45846.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5185E-06 | 7.3691E-09 | 4.7636E-12 | -1.2584E-14 | -2.4856E-17 | 4.8059E-20 |
| 2 | -0.63815 | -1.2508E-06 | 6.384E-09 | 4.7562E-11 | 1.4176E-14 | -4.9901E-16 | 8.3998E-19 |
| 10 | 0 | -1.5142E-05 | -4.4556E-08 | -3.0808E-11 | -6.7076E-14 | 5.5962E-16 | -1.1087E-17 |
| 11 | 0 | -2.0551E-05 | -6.2752E-08 | -8.1184E-11 | -4.5191E-13 | -2.5842E-15 | -8.2754E-18 |
| 13 | -0.15056 | 3.9089E-06 | 3.9114E-08 | 5.7323E-10 | -1.5401E-11 | 1.1304E-13 | -2.6062E-16 |
| 14 | 0 | 3.0798E-06 | 4.7174E-08 | -1.8457E-10 | -6.3064E-13 | 8.2234E-15 | -1.6018E-17 |
| 21 | -1.152 | -7.1191E-07 | -9.7735E-10 | -3.5332E-13 | -2.1057E-14 | -1.2971E-17 | -1.13E-19 |
| 22 | 0 | 5.3521E-06 | -8.8466E-09 | 1.2274E-11 | -4.4594E-15 | -1.7331E-16 | 1.283E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.529 | mm | 0.126 | printed | table |
| magnification_1 | magnification | position 1 | -0.0043 |  | 6e-05 | printed | table |
| f_2 | focal length | position 2 | 39.572 | mm | 0.158 | printed | table |
| magnification_2 | magnification | position 2 | -0.0054 |  | 6e-05 | printed | table |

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
- Surface 4: the radius lacks its minus sign in the text. With it the printed focal length and the
  printed power of the second lens follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
