# Infrared camera lens, 3 elements, 3.59 mm, f/2.02

- lens: US12181645B2/embodiment-1
- source: US12181645B2
- example: Embodiment 1, in text.md
- type: infrared camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.02
- half_field_deg: 33
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens by Jiangxi Lianchuang Electronic Co., Ltd. from the patent "Infrared optical
imaging lens, camera module and driving monitor system". It has 3 elements and four aspheric
surfaces. The focal length is 3.59 mm at f/2.02, with a half field of 33 degrees. It looks at the
driver of a car in near infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.844 | 1 | 1.52 / 64.2 | element 1 |
| 3 | 12.751 | 0.85 | air |  |
| 4 | -1.479 | 0.93 | 1.62 / 63.9 | element 2, asphere |
| 5 | -1.003 | 0.06 | air | asphere |
| 6 | 4.209 | 0.726 | 1.81 / 40.9 | element 3, asphere |
| 7 | 1.595 | 0.3 | air | asphere |
| 8 | infinity | 0.3 | 1.52 / 64.2 | plane plate, filter |
| 9 | infinity | 0.58 | air |  |
| 10 | infinity | 0.4 | 1.52 / 64.2 | plane plate |
| 11 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0.302 | -2.5E-02 | 2.413E-03 | -6.7E-02 | 1.3E-01 | -3.7E-02 |
| 5 | -3.369 | -1.83E-01 | 1.1E-01 | -6.2E-02 | 2.2E-02 | -1.669E-05 |
| 6 | -14.484 | -5.5E-02 | 1.7E-02 | -1.567E-03 | -1.395E-03 | 2.954E-04 |
| 7 | -9.291 | -5.2E-02 | 1.5E-02 | -4.022E-03 | 4.277E-04 | -1.258E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.108 | printed | Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.125 | mm | 0.12 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glasses is printed with two decimals only, so the focal length is 1 to 3 % off at
  the d line. With full glass values at 940 nm it follows within 0.3 %. The lens is made for 800 to
  1100 nm.
- The paraxial focus lies 0.03 mm behind the last surface with the indices of this table, and 0.09
  mm with full glass values at 940 nm; the patent prints 0.125 mm.
- The table prints the field of this lens as "6". It is read as 66 degrees, as for the other lenses.
- Misprint corrected: A10 of surface 6 (S5) is -1.395E-03. The text prints it without the minus
  sign. With the sign the spot at 27 degrees falls from 330 to 11 µm, and the image height follows
  the printed ratio IH/(f tan θ) = 1.023.
- The table was read by an AI from the text of the patent and traced before it was taken.
