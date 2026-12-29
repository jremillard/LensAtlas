# Projection lens for a television tube, 81.99 mm

- lens: US5633757A/table-2
- source: US5633757A
- example: Table II (embodiment 2), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 81.99
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Goldstar (LG). It throws the picture of a one-color tube on a
screen of 60 to 70 inches. The strong second group is a cemented pair of glass, against the color
errors of the green tube; the other lenses are aspheric plastic. A cooling liquid stands between the
last lens and the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1111.736 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 78 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.41966 | 6.335 | 1.4915 / 57.9 | asphere |
| 2 | 95.944 | 18.09 | air | asphere |
| 3 | infinity | 15 | air | stop |
| 4 | 67.49192 | 24.342 | 1.6031 / 60.7 |  |
| 5 | -87.33557 | 3.62 | 1.7552 / 27.5 |  |
| 6 | -163.49488 | 11.27 | air |  |
| 7 | -708.77108 | 6.596 | 1.4915 / 57.9 | asphere |
| 8 | -134.91412 | 33 | air | asphere |
| 9 | -46.45925 | 3.172 | 1.50 / 52.0 | asphere |
| 10 | -47.1315 | 9 | 1.435 | cooling liquid |
| 11 | infinity | 13 | 1.563 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.11598 | -1.3182E-07 | -4.938E-10 | 4.7255E-14 | 1.8457E-17 |
| 2 | 2.87012 | -2.3375E-07 | -6.1698E-10 | 1.8039E-13 | -3.4885E-17 |
| 7 | 0 | 4.1461E-07 | 6.9743E-10 | 1.1311E-12 | -6.679E-16 |
| 8 | 10.98191 | 2.1471E-06 | 4.4243E-10 | 1.8415E-12 | -6.677E-16 |
| 9 | 0.48931 | -2.749E-06 | 3.4343E-09 | -2.4653E-12 | 8.7469E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.99 | mm | 0.33 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: the patent prints the radius -76.41966. The sign is a misprint: only with +76.41966 is
  the printed power of the first lens (f0/f1 = 0.119) right.
- Surface 5: the thickness is printed as "3620", read as 3.620. The Abbe number of the second lens
  is printed as "6-", read as 60.7, as in the other lenses and in Table IX.
- The focal length comes out 0.3 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
