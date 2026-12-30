# Optics of a virtual-reality helmet with an intermediate picture, 8 plastic lenses, field 70 degrees, f = 12.7 mm

- lens: US5559637A/table-6
- source: US5559637A
- example: Table 6, Example 6
- type: eyepiece
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.9
- half_field_deg: 35.0
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece with a relay by Corning for a helmet display. The table runs from the eye to the small
screen. 8 lenses of acrylic and styrene form a first picture near the thick field lens and carry it
on to the screen. A thick lens with a wavy aspheric form next to the screen flattens the picture
without a strong negative lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the e line (546.1 nm). The patent names acrylic and styrene only; 1.49354 and
  1.59529 are used, with which the printed focal lengths follow.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 19.2 | air | pupil of the eye, stop |
| 2 | -58.636 | 10 | 1.49354 / 57.2 | ACRYLIC |
| 3 | -20.9887 | 24 | air | asphere |
| 4 | infinity | 32 | air | flat folding mirror, unfolded |
| 5 | 675.5401 | 11 | 1.49354 / 57.2 | ACRYLIC |
| 6 | -82.5756 | 0.192 | air | asphere |
| 7 | 675.5401 | 11 | 1.49354 / 57.2 | ACRYLIC |
| 8 | -82.5756 | 103.5256 | air | asphere |
| 9 | infinity | 20 | air | flat folding mirror, unfolded |
| 10 | 44.6622 | 8 | 1.49354 / 57.2 | ACRYLIC, asphere |
| 11 | -31.0249 | 0.95 | air |  |
| 12 | -24.3594 | 2 | 1.59529 / 30.9 | STYRENE |
| 13 | -54.8983 | 0.2 | air |  |
| 14 | 44.6622 | 8 | 1.49354 / 57.2 | ACRYLIC, asphere |
| 15 | -31.0249 | 0.95 | air |  |
| 16 | -24.3594 | 2 | 1.59529 / 30.9 | STYRENE |
| 17 | -54.8983 | 20.08791 | air |  |
| 18 | 16 | 7 | 1.49354 / 57.2 | ACRYLIC |
| 19 | -31.188 | 8.07489 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5154E-06 | -3.21E-07 | 4.009E-10 | 5.416E-12 | -2.4404E-14 | 3.2668E-17 |
| 6 | 3 | -1.2464E-06 | 1.5319E-09 | 4.6979E-13 | -1.064E-15 | 4.5548E-19 | 1.8313E-23 |
| 8 | 3 | -1.2464E-06 | 1.5319E-09 | 4.6979E-13 | -1.064E-15 | 4.5548E-19 | 1.8313E-23 |
| 10 | 0 | 2.0238E-06 | 2.2361E-08 | -1.0468E-10 | 4.7241E-13 | 2.0573E-17 | 1.333E-19 |
| 14 | 0 | 2.0238E-06 | 2.2361E-08 | -1.0468E-10 | 4.7241E-13 | 2.0573E-17 | 1.333E-19 |
| 19 | -4.9135 | 6.2842E-04 | -2.2704E-06 | -1.3346E-08 | 7.3415E-11 | 1.2138E-12 | -7.1008E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -12.6997 | mm | 0.0508 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- The surfaces 4 and 9 are flat mirrors that fold the path. The system is unfolded here. The signs
  of all distances are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
