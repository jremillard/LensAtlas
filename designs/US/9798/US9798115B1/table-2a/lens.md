# Tiny wafer lens for endoscopes, 0.377 mm f/3, field 110 degrees, example 2

- lens: US9798115B1/table-2a
- source: US9798115B1
- example: Tables 2A to 2C, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.377
- f_number: 3.0
- wavelength_um: 0.5893
- reading: AI

## Description

A camera lens two millimeters long by OmniVision for endoscopes, from the patent "Compact
three-surface wafer-level lens systems". Three small lenses are molded onto glass plates, many at
once on a whole wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the D line (589.3 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Aperture: 0.186 mm diameter at the stop.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.517 / 63 | 426 |
| 2 | infinity | 0.02 | 1.511 / 57 | 422 |
| 3 | 0.235 | 0.1854 | air | 423, asphere |
| 4 | 0.3923 | 0.1045 | 1.610 / 26 | 432/433, asphere |
| 5 | infinity | 0.155 | 1.517 / 63 | 436 |
| 6 | infinity | 0.25 | 1.517 / 63 | 438/STO, aperture stop |
| 7 | infinity | 0.1491 | 1.511 / 57 | 434 |
| 8 | -0.2713 | 0.05 | air | 435, asphere |
| 9 | infinity | 0.305 | 1.517 / 63 | 456 |
| 10 | infinity | 0.4 | 1.517 / 63 | CG |
| 11 | infinity | 0.045 | air | Gap |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.9938 | 2.4879E+00 | -2.950964E+02 | 6.9950508E+03 | -8.9494648E+04 | 4.3440813E+05 | 0 |
| 4 | -5.2191 | 6.7075E+00 | -1.751863E+02 | 4.5318931E+03 | -1.3143742E+05 | 1.4438684E+06 | 0 |
| 8 | -12.6263 | -4.73573E+01 | 1.7708289E+03 | -5.0302723E+04 | 9.89619E+05 | -1.1133684E+07 | 5.3006285E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.377 | mm | 0.0013 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 2.0045 | mm | 0.041 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed is a working F-number of 3.
- With the printed object distance of 10 the light on the axis is sharpest 0.0448 behind the cover
  glass at full aperture, the table prints 0.045. So the table with all aspheric terms is right.
- The spaces of the table add up to 1.9640, while the text prints a total length of 2.0045; the
  table is kept, as the image falls into place with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
