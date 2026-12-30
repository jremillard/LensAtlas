# Endoscope with one relay of plain rods, 80 degrees

- lens: US6049422A/embodiment-2
- source: US6049422A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- magnification: 0.1458
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a stiff endoscope with one relay stage only, by Olympus. A short wide-angle objective
looks 80 degrees wide, and long glass rods carry the picture out of the body. Most of the rods have
flat ends and serve only to stretch the way of the light. There is no eyepiece in this table. From
the patent "Optical system for non-flexible endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 30 from surface 1.
- Stop: 3.7192 behind surface 5, as printed in the patent.
- Numerical aperture at the object 0.0066.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.769 / 64.15 |  |
| 2 | infinity | 1.1 | air |  |
| 3 | infinity | 0.6 | 1.78472 / 25.76 |  |
| 4 | 3.8489 | 1.1086 | air |  |
| 5 | infinity | 12.9 | 1.8061 / 40.92 |  |
| 6 | -7.1565 | 0.5 | air |  |
| 7 | 18.0015 | 5.8 | 1.58313 / 59.38 |  |
| 8 | -5.3 | 1.1 | 1.84666 / 23.78 |  |
| 9 | infinity | 1.1457 | air |  |
| 10 | 7.1293 | 4.53 | 1.51633 / 64.14 |  |
| 11 | -7.1293 | 2.5 | 1.71999 / 50.25 |  |
| 12 | -36.4579 | 5.1711 | air |  |
| 13 | infinity | 7 | air | first picture |
| 14 | 43.0763 | 34.0161 | 1.48749 / 70.23 |  |
| 15 | infinity | 2 | air |  |
| 16 | infinity | 50 | 1.72916 / 54.68 |  |
| 17 | infinity | 2 | air |  |
| 18 | infinity | 50 | 1.72916 / 54.68 |  |
| 19 | infinity | 1.0372 | air |  |
| 20 | 45.1888 | 5.74 | 1.58913 / 61.14 |  |
| 21 | -18.7595 | 2 | 1.8044 / 39.59 |  |
| 22 | -40.7567 | 1.1907 | air |  |
| 23 | infinity | 50 | 1.72916 / 54.68 |  |
| 24 | infinity | 2 | air |  |
| 25 | infinity | 50 | 1.72916 / 54.68 |  |
| 26 | infinity | 2 | air |  |
| 27 | infinity | 34.0161 | 1.48749 / 70.23 |  |
| 28 | -43.0763 | 6.9999 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance of the second picture behind the last surface |  | 6.9999 | mm | 0.01 | printed | table, d28 |
| field_image | distance of the first picture behind surface 12 |  | 5.1711 | mm | 0.01 | printed | table, d12 |
| image_height | height of the second picture | field 40 degrees, stop inside the first rod | 3.15 | mm | 0.03 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints d3 = 1.6. The printed lengths L = 37.1554 to the first picture and L12
  = 337.1554 to the second are both 1 mm shorter than its sums. With d3 = 0.6 both sums are right,
  and both pictures lie within 0.001 mm of the printed places (0.012 mm off with 1.6).
- The printed numerical aperture, 0.045, is that of the light at the second picture. With the
  magnification of 0.1458 this is 0.0066 at the object.
- Stop: the text calls it an imaginary stop inside the prism, 3.7192 mm behind surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
