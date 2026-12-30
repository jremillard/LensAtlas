# Endoscope objective, 3 elements, field 140 degrees

- lens: US10831001B2/example-8
- source: US10831001B2
- example: Example 8, tables 15 and 16 in text.md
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
| 1 | infinity | 0.297 | 1.5312 / 56.0 |  |
| 2 | 0.408 | 0.0661 | air | asphere |
| 3 | 0.567 | 0.45 | 1.6141 / 25.3 | asphere |
| 4 | 0.432 | 0.0503 | air | asphere |
| 5 | infinity | 0.01 | air | stop |
| 6 | 0.231 | 0.25 | 1.5312 / 56.0 | asphere |
| 7 | -1.04 | 0.322 | air | asphere |
| 8 | infinity | 0.405 | 1.5168 / 64.2 | cover glass |
| 9 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.642301 | 8.52198E+00 | -1.43769E+02 | -6.48423E+00 | 1.56548E+03 |
| 3 | -1.50437 | 6.03273E+00 | -2.43533E+02 | 8.15699E+02 | 3.05956E+02 |
| 4 | 0 | -2.74392E+01 | -4.04452E+03 | 2.14129E+05 | 1.55344E+06 |
| 6 | 0 | -6.05722E+01 | 2.95632E+03 | -1.4139E+04 | -4.38597E+06 |
| 7 | -1.5 | -2.59252E+00 | 1.10472E+02 | 2.15127E+03 | 1.77583E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
