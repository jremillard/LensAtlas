# Optics of a virtual-reality helmet with an intermediate picture, 5 plastic lenses, field 61 degrees, f = 15 mm

- lens: US5559637A/table-4
- source: US5559637A
- example: Table 4, Example 4
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3.0
- half_field_deg: 30.5
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece with a relay by Corning for a helmet display. The table runs from the eye to the small
screen. 5 lenses of acrylic and styrene form a first picture near the thick field lens and carry it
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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | pupil of the eye, stop |
| 2 | -71.5278 | 8 | 1.49354 / 57.2 | ACRYLIC |
| 3 | -21.1064 | 56.57085 | air | asphere |
| 4 | 138.2575 | 15 | 1.49354 / 57.2 | ACRYLIC |
| 5 | -45.8961 | 99.64487 | air | asphere |
| 6 | 16.4768 | 11 | 1.49354 / 57.2 | ACRYLIC |
| 7 | -12.1404 | 0.2 | air | asphere |
| 8 | -15.168 | 2 | 1.59529 / 30.9 | STYRENE, asphere |
| 9 | 789.5538 | 18.28585 | air | asphere |
| 10 | 33.4153 | 6 | 1.59529 / 30.9 | STYRENE, asphere |
| 11 | -19.4447 | 8.28784 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.0807E-05 | -2.3962E-07 | -9.2108E-10 | 6.76E-12 | 1.9246E-14 | -1.074E-16 |
| 5 | 0 | -4.6999E-06 | 5.0834E-09 | 2.259E-12 | -1.9168E-15 | -6.2665E-18 | 5.0428E-21 |
| 7 | -3 | -3.5892E-05 | -8.0915E-07 | 1.8016E-08 | 7.6667E-11 | -1.463E-12 | -4.9539E-15 |
| 8 | 0 | 2.951E-05 | -5.9812E-07 | 5.4454E-09 | 1.1894E-10 | 1.5439E-12 | -3.0445E-14 |
| 9 | 0 | -2.6302E-06 | -6.6902E-08 | 1.7895E-09 | -7.8375E-12 | -3.3252E-14 | 6.0713E-15 |
| 10 | 4.9135 | -5.1905E-04 | 2.4229E-06 | 2.053E-08 | -9.5891E-11 | -3.8615E-12 | 2.8041E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -15.0006 | mm | 0.06 | printed | below the table |
| length | distance from the eye to the screen |  | 244.989 | mm | 0.98 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
