# Zoom lens, 5 elements, 30.9 to 72.82 mm, f/4.85 to 7.56

- lens: US6064533A/table-1
- source: US6064533A
- example: Tables 1A to 1C in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 30.9 to 72.82
- f_number: 4.85 to 7.56
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak from the patent "Zoom assembly". It has 5 elements and 2 aspheric
surfaces. The focal length is 30.9 to 72.82 mm at f/4.85 to 7.56. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 30.9 | 4.85 | 2.219 | 7.494 | 8.69 |
| 2 | 38.29 | 5.44 | 4.211 | 5.502 | 13.74 |
| 3 | 47.44 | 6.06 | 5.94 | 3.773 | 19.9 |
| 4 | 58.78 | 6.78 | 7.432 | 2.281 | 27.44 |
| 5 | 72.82 | 7.56 | 8.713 | 1 | 36.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.957 | 3.26 | 1.606 / 43.9 | element 1 |
| 2 | -56.759 | 1 | 1.762 / 26.5 | element 2 |
| 3 | 19.858 | 4 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -7.718 | 1 | 1.497 / 81.6 | element 3 |
| 6 | -12.647 | 0.25 | air |  |
| 7 | 25.924 | 4.474 | 1.502 / 56.28 | element 4 |
| 8 | -10.179 | d8 | air | asphere |
| 9 | -10.213 | 1.7 | 1.586 / 60.72 | element 5, asphere |
| 10 | 207.317 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | -1.07394 | 5.5158E-05 | 9.3444E-06 | -6.9206E-07 | 2.4416E-08 | -4.2091E-10 | 2.7688E-12 | 0 | 0 |
| 9 | -0.23112 | 1.6177E-04 | 3.10329E-06 | -2.2765E-07 | 7.9975E-09 | -1.4109E-10 | 6.14E-13 | 1.2934E-14 | -1.2741E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.55 | printed | Tables 1A to 1C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.69 | mm | 0.4 | printed | Tables 1A to 1C in text.md |
| f_2 | focal length | position 2 | 38.29 | mm | 0.55 | printed | Tables 1A to 1C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.74 | mm | 0.4 | printed | Tables 1A to 1C in text.md |
| f_3 | focal length | position 3 | 47.44 | mm | 0.55 | printed | Tables 1A to 1C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 19.9 | mm | 0.4 | printed | Tables 1A to 1C in text.md |
| f_4 | focal length | position 4 | 58.78 | mm | 0.55 | printed | Tables 1A to 1C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 27.44 | mm | 0.4 | printed | Tables 1A to 1C in text.md |
| f_5 | focal length | position 5 | 72.82 | mm | 0.55 | printed | Tables 1A to 1C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 36.68 | mm | 0.4 | printed | Tables 1A to 1C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first two lenses are cemented. The table prints the index of the second one in the line of
  surface 3; it belongs to the 1.0 mm behind surface 2, and the 4.0 mm are the air in front of the
  stop.
- The last two aspheric terms, AJ = 0.12934E-13 and AK = -0.12741E-15, stand alone in their lines,
  without telling to which of the two surfaces they belong. They belong to R_8 (surface 9 here):
  only so do the rays meet over the field (0.03 to 0.1 mm at 16 mm height, against 2 to 8 mm if they
  belonged to R_7).
- All focal lengths and back foci are 0.3 to 0.8 percent shorter than printed, because the indices
  are printed with three decimals only.
- The F-numbers are calculated from the printed diameters of the stop, 4.94, 5.46, 6.06, 6.71 and
  7.44 mm.
- US6108146A has the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
