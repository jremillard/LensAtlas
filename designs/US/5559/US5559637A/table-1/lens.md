# Optics of a virtual-reality helmet with an intermediate picture, 5 plastic lenses, field 60 degrees, f = 14.99 mm

- lens: US5559637A/table-1
- source: US5559637A
- example: Table 1, Example 1
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3.0
- half_field_deg: 30.0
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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | pupil of the eye, stop |
| 2 | -22.9729 | 8 | 1.49354 / 57.2 | ACRYLIC |
| 3 | -15.6086 | 53.09448 | air | asphere |
| 4 | 120.5446 | 15 | 1.49354 / 57.2 | ACRYLIC |
| 5 | -42.4406 | 106.6894 | air | asphere |
| 6 | 15.2105 | 11 | 1.49354 / 57.2 | ACRYLIC |
| 7 | -18.5372 | 1.38349 | air | asphere |
| 8 | -18.1925 | 2 | 1.59529 / 30.9 | STYRENE, asphere |
| 9 | -80.3247 | 15.63746 | air |  |
| 10 | 66.3315 | 5 | 1.49354 / 57.2 | ACRYLIC, asphere |
| 11 | -11.3889 | 7.35031 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.356E-05 | -2.4581E-07 | 1.6628E-11 | 2.4275E-12 | 6.5109E-15 | -3.4614E-17 |
| 5 | 0 | -1.0887E-06 | 1.4577E-10 | 2.6397E-12 | 2.2942E-15 | -3.7671E-18 | 6.4132E-22 |
| 7 | -3 | 8.9328E-06 | -1.1283E-07 | 9.5436E-10 | 1.5455E-12 | -7.9841E-14 | -1.9438E-15 |
| 8 | 0 | 2.329E-06 | -9.3499E-07 | 6.8544E-09 | 8.7586E-11 | -1.9058E-13 | -1.3501E-14 |
| 10 | 4.9135 | -8.6303E-04 | 2.0708E-06 | 2.9765E-08 | -5.0935E-11 | -4.2623E-12 | -9.3135E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -14.9943 | mm | 0.06 | printed | below the table |
| length | distance from the eye to the screen |  | 245.155 | mm | 0.981 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- The table was read by an AI from the text of the patent and traced before it was taken.
