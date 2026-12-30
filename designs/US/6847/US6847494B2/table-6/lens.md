# Magnifier for a small display, 3 aspheric elements, 13 mm

- lens: US6847494B2/table-6
- source: US6847494B2
- example: Table 6, figure 6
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
- Image: surface 11, sphere with the radius -28.9.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17 | air | eye |
| 2 | 6.1438 | 3.188 | 1.492 / 57.8 | element 1, asphere |
| 3 | 95.4845 | 0.335 | air |  |
| 4 | 26.9536 | 1.28 | 1.583 / 30.1 | element 2 |
| 5 | 4.6575 | 0.744 | air | asphere |
| 6 | 7.1693 | 3.314 | 1.492 / 57.8 | element 3 |
| 7 | -12.0107 | 2.657 | air | asphere |
| 8 | infinity | 0.33 | 1.550 / 55.0 | plate |
| 9 | infinity | 4.635 | air |  |
| 10 | infinity | 0.725 | 1.570 / 55.0 | cover glass |
| 11 | -28.9 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.07848 | -9.597174E-06 | 6.443622E-08 | 8.515111E-08 | -8.389589E-10 |
| 5 | -0.9062283 | 0 | 0 | 0 | 0 |
| 7 | 0 | 6.436675E-04 | 7.271238E-06 | -3.21657E-07 | 2.184924E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 0.725 | mm | 0.06 | printed | table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the "diaphragm" of the table, 17 mm in front of the lens, where the eye is.
- The last row of the table, a curved surface behind the cover glass, is the curved picture surface
  that the text describes. It fits: near the axis the light meets within 0.06 mm of it.
- Field: at least 10 degrees to each side.
- The indexes are used as printed for 560 nm, without saying for which color they are.
- The table was read by an AI from the text of the patent and traced before it was taken.
