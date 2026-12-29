# Projection television lens with seven lenses, corrected for color, f = 94.63 mm

- lens: US4924244A/table-4
- source: US4924244A
- example: embodiment 3 (Table 4), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 94.63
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
| 1 | 994.84 | 3 | 1.6242 / 36.30 |  |
| 2 | 170 | 13 | 1.6229 / 60.34 |  |
| 3 | -952.569 | 2 | air |  |
| 4 | 72.187 | 8.6151 | 1.4934 | asphere |
| 5 | 65.174 | 26.239 | air | asphere |
| 6 | 100.16 | 28 | 1.6229 / 60.34 |  |
| 7 | -65 | 2.4 | 1.7921 / 25.70 |  |
| 8 | -102.162 | 8 | air |  |
| 9 | infinity | 24.731 | air | aperture |
| 10 | -217.793 | 8.55 | 1.4934 | asphere |
| 11 | -104.932 | 26 | air | asphere |
| 12 | -44.189 | 3.67 | 1.4934 | asphere |
| 13 | -70 | 10.9 | 1.4446 | cooling liquid |
| 14 | infinity | 13.4 | 1.5399 |  |
| 15 | -341.28 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -4.69754 | 6.5598E-08 | -1.3028E-09 | 4.6592E-13 | -5.6169E-17 |
| 5 | 0.435821 | -1.3933E-06 | -1.064E-09 | 5.2906E-13 | -9.135E-17 |
| 10 | 17.617 | 1.1842E-06 | 1.1907E-09 | 1.6146E-13 | -3.2795E-16 |
| 11 | -11.616 | 8.5078E-07 | 1.5334E-09 | 3.9254E-13 | -3.0965E-16 |
| 12 | -2.00175 | -5.2509E-07 | 5.9289E-10 | -8.512E-13 | 3.538E-16 |
| 15 | 4.58135 | 2.3355E-07 | -1.1824E-10 | 1.4486E-14 | -5.5873E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94.63 | mm | 1.61 | printed | embodiment 3 (Table 4) in text.md |
| magnification | magnification, printed as 9.5x from the tube to the screen |  | -0.1053 |  | 0.000421 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.12 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number, the field and the magnification are printed for the first embodiment. The following
  ones are described only by their tables.
- The printed focal length is the one with a flat inside of the tube glass (94.593 mm calculated).
  With the printed curved inside, as in this table, it is 96.091 mm.
- Two conic constants have lost their minus sign in the text (surface 4: 4.9754, surface 12:
  2.00175), and the first one a digit. This lens differs from the one of Table 3 only in the last
  digits, which has -4.69768 and -2.00210. So -4.69754 and -2.00175 are used. The r^8 term of
  surface 4 is printed as 4.692e-13 and taken as 4.6592e-13, for the same reason. The rays then meet
  within 0.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
