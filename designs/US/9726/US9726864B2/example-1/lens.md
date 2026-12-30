# Teleconverter with a camera lens, 12 elements, f/2.05

- lens: US9726864B2/example-1
- source: US9726864B2
- example: Example 1 with Table 7, in text.md
- type: teleconverter
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.05
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: AI

## Description

A teleconverter with a camera lens by Fujifilm from the patent "Teleconverter lens and imaging
apparatus". It has 12 elements with 2 aspheric surfaces. The first eight surfaces are the converter,
the others the camera lens of Table 7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter 16.01.
- Half field: 22.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.15 | 11.03 | 1.48749 / 70.2 |  |
| 2 | 108.46 | 13.94 | air |  |
| 3 | 75.067 | 1.7 | 1.84666 / 23.8 |  |
| 4 | 27.749 | 0.96 | air |  |
| 5 | 36.827 | 4.01 | 1.6968 / 55.5 |  |
| 6 | 14.847 | 1.05 | air |  |
| 7 | 15.456 | 4.68 | 1.5927 / 35.3 |  |
| 8 | 84.22 | 6.7 | air |  |
| 9 | 29.787 | 0.91 | 1.74077 / 27.8 |  |
| 10 | 10.216 | 3.07 | 1.883 / 40.8 |  |
| 11 | 85.567 | 0.9 | air |  |
| 12 | infinity | 5.01 | air | stop |
| 13 | -15.211 | 1.7 | 1.883 / 40.8 |  |
| 14 | -11.699 | 0.3 | air |  |
| 15 | -10.059 | 0.91 | 1.5927 / 35.3 |  |
| 16 | 13.211 | 7.36 | 1.883 / 40.8 |  |
| 17 | -18.976 | 0.2 | air |  |
| 18 | 47.945 | 2.5 | 1.56865 / 58.6 | asphere |
| 19 | 89.234 | 5.13 | air | asphere |
| 20 | -12.593 | 1.1 | 1.8081 / 22.8 |  |
| 21 | -45.06 | 0.2 | air |  |
| 22 | 46.628 | 2.88 | 1.883 / 40.8 |  |
| 23 | infinity | 2.5 | air |  |
| 24 | infinity | 2.8 | 1.5168 / 64.2 | plane plate |
| 25 | infinity | 1.274823 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18 | 0 | 1.359265E-04 | 3.7162356E-06 | -6.5383916E-05 | 1.2224508E-05 | -6.7024023E-07 | -7.0851318E-08 | -1.4834043E-09 | 4.694365E-10 | 7.0944713E-11 | 4.0056802E-12 | -2.5358331E-13 | -6.2786396E-14 | -7.2519329E-15 | -6.2665147E-16 | -1.2454499E-16 | 7.5045399E-18 | 9.487108E-18 | -7.9734604E-19 |
| 19 | 0 | -3.6381176E-04 | 1.5137686E-03 | -1.4708597E-03 | 6.8718645E-04 | -1.7619011E-04 | 2.2970993E-05 | -1.2455617E-06 | 1.7608222E-07 | -6.3140576E-08 | 5.2054679E-09 | 6.6772864E-10 | -9.4611209E-11 | -3.2254693E-12 | 5.9858623E-13 | 2.3337864E-14 | -1.1788037E-15 | -3.5021994E-16 | 1.8725398E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.83 | mm | 0.13 | printed | 1.384 (printed magnification) times 23.72 mm (camera lens of Table 7 alone) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length, only that the converter makes it 1.384 times longer. The camera
  lens of Table 7 alone has 23.72 mm by the table.
- The entrance pupil is the focal length that follows from the table, 32.82 mm, divided by the
  printed F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
