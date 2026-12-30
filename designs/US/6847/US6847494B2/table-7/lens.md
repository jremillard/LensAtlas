# Magnifier for a small display, 3 aspheric elements, 13 mm

- lens: US6847494B2/table-7
- source: US6847494B2
- example: Table 7, figure 7
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.56
- reading: AI

## Description

A plastic magnifying lens of about 20 times for looking at a tiny electronic display, by Kodak.
Three lenses, the middle one of a plastic with more color spread, cancel the color errors without a
diffractive surface. The gap in front of the display has room for a beam splitter that lights it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Field: not given in the lens table.
- Image: surface 11, sphere with the radius -28.7621.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17 | air | eye |
| 2 | 6.2147 | 3.339 | 1.492 / 57.8 | element 1, asphere |
| 3 | -224.8469 | 0.21 | air |  |
| 4 | 26.8436 | 1.423 | 1.583 / 30.1 | element 2 |
| 5 | 3.6556 | 0.939 | air | asphere |
| 6 | 4.8175 | 3.574 | 1.492 / 57.8 | element 3, asphere |
| 7 | -16.4096 | 2.444 | air |  |
| 8 | infinity | 0.33 | 1.550 / 55.0 | plate |
| 9 | infinity | 4.635 | air |  |
| 10 | infinity | 0.725 | 1.570 / 55.0 | cover glass |
| 11 | -28.7621 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.356842 | 0 | 0 | 0 | 0 |
| 5 | -1.567493 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.473807E-03 | -1.801932E-05 | 6.771738E-07 | -1.057451E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 0.725 | mm | 0.06 | printed | table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the "diaphragm" of the table, 17 mm in front of the lens, where the eye is.
- The last row of the table, a curved surface behind the cover glass, is the curved picture surface
  that the text describes. It fits: near the axis the light meets within 0.06 mm of it.
- Field: at least 10 degrees to each side.
- The indexes are used as printed for 560 nm, without saying for which color they are.
- Surface 5 of the table is printed with the curvature 0.2075765 and the radius 4.8616, which do not
  fit together. The curvature is used here (radius 4.8175): with it the light comes to a point twice
  as sharply (0.16 instead of 0.33 wavelengths).
- The table was read by an AI from the text of the patent and traced before it was taken.
