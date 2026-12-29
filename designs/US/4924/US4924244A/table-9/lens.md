# Projection television lens with seven lenses, corrected for color, f = 92.5 mm

- lens: US4924244A/table-9
- source: US4924244A
- example: embodiment 7 (Table 9), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 92.5
- f_number: 1.2
- half_field_deg: 35.0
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

- Object at a distance of 996.2 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 753.724 | 3 | 1.6242 / 36.30 |  |
| 2 | 200 | 15 | 1.6229 / 60.34 |  |
| 3 | 44196.7 | 2 | air |  |
| 4 | 98.5674 | 8.6151 | 1.4936 | asphere |
| 5 | 106.493 | 26.981 | air | asphere |
| 6 | 95.0076 | 26 | 1.6229 / 60.34 |  |
| 7 | -60 | 2.4 | 1.6242 / 36.30 |  |
| 8 | -144.07 | 5 | air |  |
| 9 | infinity | 34.245 | air | aperture |
| 10 | 1386.84 | 7.348 | 1.4936 | asphere |
| 11 | -357.528 | 23.557 | air | asphere |
| 12 | -43 | 3.667 | 1.4936 | asphere |
| 13 | -55 | 2.37 | 1.4578 | cooling liquid |
| 14 | infinity | 15.5 | 1.5401 |  |
| 15 | -1000 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -7.57444 | -4.9671E-07 | -1.1978E-09 | 5.5781E-13 | -7.6181E-17 |
| 5 | 1.1974 | -1.3373E-06 | -8.7742E-10 | 5.8827E-13 | -9.1165E-17 |
| 10 | -39658.1 | -1.1723E-06 | -4.283E-10 | -1.6972E-13 | 7.2669E-18 |
| 11 | 53.7054 | -5.578E-07 | 3.1248E-10 | -3.6271E-13 | 1.5937E-16 |
| 12 | -1.06867 | -1.086E-06 | 1.0983E-09 | -5.9134E-13 | 1.3166E-16 |
| 15 | 4.58135 | 2.3355E-07 | -1.1824E-10 | 1.4486E-14 | -5.5873E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 92.5 | mm | 0.58 | printed | embodiment 7 (Table 9) in text.md |
| magnification | magnification, printed as 9.5x from the tube to the screen |  | -0.1053 |  | 0.000421 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (92.539 mm calculated).
  With the printed curved inside, as in this table, it is 93.028 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
