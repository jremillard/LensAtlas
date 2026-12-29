# Projection television lens with seven lenses, corrected for color, f = 94.412 mm

- lens: US4924244A/table-5
- source: US4924244A
- example: embodiment 4 (Table 5), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 94.412
- f_number: 1.22
- half_field_deg: 32.2
- wavelength_um: 0.545
- reading: AI

## Description

A lens for a projection television, by Hitachi. It throws the picture of a small, very bright
picture tube onto a large screen; a set has three of them, for red, green and blue. It has seven
lenses. Four glass lenses, glued in pairs, correct the color error, and three plastic lenses have
aspheric surfaces. The space between the last lens and the tube is filled with a cooling liquid. The
inside of the tube is curved and aspheric. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (545 nm); the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1008 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1109.607 | 3 | 1.6242 / 36.30 |  |
| 2 | 200 | 13 | 1.6229 / 60.34 |  |
| 3 | -1087.537 | 2 | air |  |
| 4 | 71.966 | 8.6151 | 1.4934 | asphere |
| 5 | 64.361 | 24.721 | air | asphere |
| 6 | 101.79 | 28 | 1.6229 / 60.34 |  |
| 7 | -65 | 2.4 | 1.7472 / 27.76 |  |
| 8 | -103.096 | 8 | air |  |
| 9 | infinity | 25.761 | air | aperture |
| 10 | -227.6 | 8.55 | 1.4934 | asphere |
| 11 | -103.701 | 26 | air | asphere |
| 12 | -44.785 | 3.67 | 1.4934 | asphere |
| 13 | -70 | 10.9 | 1.4446 | cooling liquid |
| 14 | infinity | 13.4 | 1.5399 |  |
| 15 | -341.28 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -4.70777 | 7.2587E-08 | -1.3024E-09 | 4.6224E-13 | -5.6527E-17 |
| 5 | 0.449262 | -1.3962E-06 | -1.0406E-09 | 5.2078E-13 | -9.5747E-17 |
| 10 | 23.2748 | 1.5035E-06 | 1.2597E-09 | 1.7379E-13 | -3.5285E-16 |
| 11 | -13.3215 | 9.4531E-07 | 1.7038E-09 | 4.3616E-13 | -3.8679E-16 |
| 12 | -2.05997 | -4.6055E-07 | 5.3014E-10 | -8.7862E-13 | 3.6244E-16 |
| 15 | 4.58135 | 2.3355E-07 | -1.1824E-10 | 1.4486E-14 | -5.5873E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94.412 | mm | 1.58 | printed | embodiment 4 (Table 5) in text.md |
| magnification | magnification, printed as 9.5x from the tube to the screen |  | -0.1053 |  | 0.0021 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.26 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number, the field and the magnification are printed for the first embodiment. The following
  ones are described only by their tables.
- The printed focal length is the one with a flat inside of the tube glass (94.38 mm calculated).
  With the printed curved inside, as in this table, it is 95.849 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
