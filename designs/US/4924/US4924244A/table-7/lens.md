# Projection television lens with seven lenses, corrected for color, f = 96.273 mm

- lens: US4924244A/table-7
- source: US4924244A
- example: embodiment 6 (Table 7), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 96.273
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
| 1 | 1371.482 | 3 | 1.6242 / 36.30 |  |
| 2 | 200 | 13 | 1.6229 / 60.34 |  |
| 3 | -1218.133 | 2 | air |  |
| 4 | 72.532 | 8.6151 | 1.4934 | asphere |
| 5 | 65.306 | 24.6 | air | asphere |
| 6 | 104.387 | 26 | 1.6229 / 60.34 |  |
| 7 | -55 | 2.4 | 1.6242 / 36.30 |  |
| 8 | -124.609 | 8 | air |  |
| 9 | infinity | 26.819 | air | aperture |
| 10 | -213.74 | 7.35 | 1.4934 | asphere |
| 11 | -101.141 | 30 | air | asphere |
| 12 | -48.145 | 3.67 | 1.4934 | asphere |
| 13 | -70 | 10.9 | 1.4446 | cooling liquid |
| 14 | infinity | 13.4 | 1.5399 |  |
| 15 | -341.28 | 0 | air | inside of the tube, with the phosphor, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -5.17223 | 9.6934E-08 | -1.313E-09 | 4.6534E-13 | -5.4223E-17 |
| 5 | 0.601181 | -1.4957E-06 | -1.1439E-09 | 5.9011E-13 | -1.23E-16 |
| 10 | -4.25981 | 1.3771E-06 | 1.7486E-09 | 1.3887E-13 | -4.304E-16 |
| 11 | -11.4795 | 1.1659E-06 | 2.0934E-09 | 6.7476E-13 | -5.7628E-16 |
| 12 | -3.89908 | -1.6263E-06 | 9.5345E-10 | -6.6968E-13 | 2.2835E-16 |
| 15 | 4.58135 | 2.3355E-07 | -1.1824E-10 | 1.4486E-14 | -5.5873E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.273 | mm | 1.73 | printed | embodiment 6 (Table 7) in text.md |
| magnification | magnification, printed as 9.5x from the tube to the screen |  | -0.1053 |  | 0.0021 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.17 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number, the field and the magnification are printed for the first embodiment. The following
  ones are described only by their tables.
- The printed focal length is the one with a flat inside of the tube glass (96.274 mm calculated).
  With the printed curved inside, as in this table, it is 97.847 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
