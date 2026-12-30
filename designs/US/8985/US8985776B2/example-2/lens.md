# Projection lens, 5 elements, 16.99 mm

- lens: US8985776B2/example-2
- source: US8985776B2
- example: Example 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.99
- half_field_deg: 15.4632
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Sypro Optics from the patent "Projection objective having four groups for
projecting light onto a projection surface and a projector including the projection objective". It
has 5 elements with 6 aspheric surfaces. The focal length is 16.99 mm, with a half field of 15.4632
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 900 from surface 1.
- Stop: 1.12 behind surface 4, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 15.4632172907 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.225 | 6.31 | 1.63191 / 23.4 | asphere |
| 2 | 3.794 | 1.07 | air | asphere |
| 3 | 6.68 | 1.84 | 1.8061 / 40.9 | asphere |
| 4 | 11.98 | 1.4 | air | asphere |
| 5 | -5.463 | 2.18 | 1.63191 / 23.4 | asphere |
| 6 | -10.814 | 0.47 | air | asphere |
| 7 | 33.93 | 4.23 | 1.497 / 81.5 |  |
| 8 | -6.39 | 0.5 | air |  |
| 9 | infinity | 0.7 | 1.51007 / 63.4 | plane plate |
| 10 | infinity | 12.47 | air |  |
| 11 | 11.07 | 3 | 1.84666 / 23.8 |  |
| 12 | 16.07 | 1.6 | air |  |
| 13 | infinity | 0.62 | 1.51007 / 63.4 | plane plate |
| 14 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.001113 | 4E-05 | 6.261E-07 | 3.147E-08 | -2.881E-10 |
| 2 | -0.08321 | 1.146E-04 | 6.685E-05 | 2.589E-06 | -5.9E-08 |
| 3 | -0.01518 | 3.529E-04 | 2.023E-06 | 5.167E-07 | 2.944E-08 |
| 4 | -0.04314 | -1.926E-04 | -2.314E-05 | -1.868E-08 | -6.877E-08 |
| 5 | -2.945 | -1.271E-03 | 7.105E-05 | 3.07E-06 | -1.689E-07 |
| 6 | -0.1503 | 1.067E-03 | 3.314E-05 | 5.425E-07 | 2.83E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.99 | mm | 0.068 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C2 (A4) of surface A3 is printed as -3.5290E-04, 3.5290E-04 is meant. Only
  then is the picture sharp, and evenly so over the whole field.
- C2 of surface A4 is printed as -1.9260E-94; -1.9260E-04 is taken.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp over
  the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
