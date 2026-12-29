# Projection television lens with seven lenses, corrected for color, f = 95.085 mm

- lens: US4924244A/table-1
- source: US4924244A
- example: embodiment 1 (Table 1), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 95.085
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
| 1 | 445.103 | 3 | 1.6242 / 36.30 |  |
| 2 | 200 | 13 | 1.6229 / 60.34 |  |
| 3 | 1081.915 | 2 | air |  |
| 4 | 76.114 | 8.6151 | 1.4934 | asphere |
| 5 | 70.242 | 25.53 | air | asphere |
| 6 | 99.834 | 28 | 1.6229 / 60.34 |  |
| 7 | -65 | 2.4 | 1.7921 / 25.70 |  |
| 8 | -101.368 | 8 | air |  |
| 9 | infinity | 26.45 | air | aperture |
| 10 | -235.523 | 8.55 | 1.4936 | asphere |
| 11 | -103.931 | 26 | air | asphere |
| 12 | -43.561 | 3.67 | 1.4936 | asphere |
| 13 | -65 | 10.9 | 1.4446 | cooling liquid |
| 14 | infinity | 13.4 | 1.5399 |  |
| 15 | -341.28 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -6.83879 | 6.1196E-07 | -1.2286E-09 | 3.5442E-13 | -3.7147E-17 |
| 5 | 0.813655 | -1.1438E-06 | -7.2597E-10 | 3.0261E-13 | -6.2497E-17 |
| 10 | 24.8279 | 1.1732E-06 | 9.1152E-10 | 2.9704E-13 | -3.3453E-16 |
| 11 | -10.6732 | 7.657E-07 | 1.3801E-09 | 3.5329E-13 | -3.0965E-16 |
| 12 | -2.31351 | -7.9612E-07 | 3.8242E-10 | -5.5325E-13 | 2.2152E-16 |
| 15 | 4.58135 | 2.3355E-07 | -1.1824E-10 | 1.4486E-14 | -5.5873E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95.085 | mm | 1.62 | printed | embodiment 1 (Table 1) in text.md |
| magnification | magnification, printed as 9.5x from the tube to the screen |  | -0.1053 |  | 0.0021 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.19 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (95.045 mm calculated).
  With the printed curved inside, as in this table, it is 96.557 mm.
- The r^4 term of surface 5 is printed as +1.1438e-6. With a minus sign, as in all other tables, the
  rays at the edge of the lens meet within 0.5 mm; with a plus sign they miss the picture by
  hundreds of mm. So the minus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
