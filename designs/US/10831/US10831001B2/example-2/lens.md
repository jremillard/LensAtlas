# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-2
- source: US10831001B2
- example: Example 2, tables 3 and 4 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 70.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very small three-lens objective by Nalux for endoscopes, with an aspheric surface on both sides of
each lens. The outer diameter is about 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.8 | 0.3 | 1.5312 / 56.0 | asphere |
| 2 | 0.354 | 0.0565 | air | asphere |
| 3 | 0.73 | 0.51 | 1.6141 / 25.3 | asphere |
| 4 | 0.63 | 0.0096 | air | asphere |
| 5 | infinity | 0.00942 | air | stop |
| 6 | 0.297 | 0.351 | 1.5312 / 56.0 | asphere |
| 7 | -0.587 | 0.433 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | -3.15665E+00 | 8.05514E+00 | 1.65046E+01 | -7.14776E+02 | -7.24613E+00 | -1.62249E+01 |
| 2 | -0.768 | 2.20411E-01 | -1.21651E+00 | -4.86361E+01 | 2.51042E+03 | 2.45222E+03 | 0 |
| 3 | 1.88 | 1.74433E+00 | 8.33808E+01 | -2.5038E+03 | 1.78157E+04 | -9.56947E+03 | 0 |
| 4 | 28.4 | 4.02267E+00 | -1.5321E+04 | 2.59258E+06 | -4.54464E+07 | -2.1088E+10 | 0 |
| 6 | -9.72 | 4.62584E+01 | -6.43882E+03 | 4.26465E+05 | 2.1781E+07 | -2.84689E+09 | 0 |
| 7 | -22.4 | -9.22228E+00 | 9.14832E+01 | 4.09901E+03 | -5.47297E+04 | 2.05339E+05 | -1.0019E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
