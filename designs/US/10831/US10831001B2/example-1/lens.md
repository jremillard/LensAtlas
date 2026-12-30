# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-1
- source: US10831001B2
- example: Example 1, tables 1 and 2 in text.md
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
| 1 | -1.58 | 0.288 | 1.5312 / 56.0 | asphere |
| 2 | 0.261 | 0.0603 | air | asphere |
| 3 | 0.389 | 0.385 | 1.6141 / 25.3 | asphere |
| 4 | 0.807 | 0.0295 | air | asphere |
| 5 | infinity | 0.0207 | air | stop |
| 6 | 0.391 | 0.314 | 1.5312 / 56.0 | asphere |
| 7 | -0.513 | 0.433 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.2701E-02 | 8.07148E-02 | 9.45205E-03 |
| 2 | -0.348643 | 2.20988E+00 | -2.74909E+01 | -1.31064E+01 |
| 3 | -1.40865 | 3.14383E+00 | -1.54876E+01 | -1.22233E+01 |
| 4 | -2 | -3.88796E+00 | -7.26608E+02 | 1.18448E+04 |
| 6 | -5.5 | -7.90355E+00 | 8.19983E+02 | 1.09217E+04 |
| 7 | 0.0712229 | 1.46685E+00 | 4.42827E+01 | -3.59695E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
