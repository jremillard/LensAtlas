# Laser scanning lens, 2 elements

- lens: US5652670A/example-2
- source: US5652670A
- example: Second concrete example, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 43
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 38.85 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -422.5 | 19.1 | 1.5721 |  |
| 2 | -68.15 | 38 | air | asphere |
| 3 | -750 | 5 | 1.5721 | asphere |
| 4 | -850 | 101 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.056 | 2.36E-07 | 9.011E-11 | -2.746E-14 | 6.357E-19 |
| 3 | -20 | 1.9475E-07 | -1.3926E-11 | 5.486E-17 | -8.956E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line, from the last surface |  | 101 | mm | 1 | printed | l2 of the example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The term C (r^8) of surface 3 is printed as 5.486 x 10^-14. With it the light at 40 degrees does
  not leave the lens. With 10^-17 the scan is even within 0.4 % and the focus stays within 1 mm of
  the drum up to 40 degrees, so 10^-17 is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
