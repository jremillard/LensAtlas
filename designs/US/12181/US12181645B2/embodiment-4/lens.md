# Infrared camera lens, 3 elements, 3.62 mm, f/2.01

- lens: US12181645B2/embodiment-4
- source: US12181645B2
- example: Embodiment 4, in text.md
- type: infrared camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.01
- half_field_deg: 33
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens by Jiangxi Lianchuang Electronic Co., Ltd. from the patent "Infrared optical
imaging lens, camera module and driving monitor system". It has 3 elements and four aspheric
surfaces. The focal length is 3.62 mm at f/2.01, with a half field of 33 degrees. It looks at the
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
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.421 | 1 | 1.73 / 54.7 | element 1 |
| 3 | 8.367 | 0.96 | air |  |
| 4 | -1.936 | 1.02 | 1.81 / 40.9 | element 2, asphere |
| 5 | -1.36 | 0.1 | air | asphere |
| 6 | 5.686 | 0.83 | 1.82 / 24 | element 3, asphere |
| 7 | 2.171 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.52 / 64.2 | plane plate, filter |
| 9 | infinity | 0.37 | air |  |
| 10 | infinity | 0.4 | 1.52 / 64.2 | plane plate |
| 11 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -2.676 | -7.7E-02 | -8.605E-03 | -4.3E-02 | 7E-02 | -2.1E-02 |
| 5 | -3.004 | -9E-02 | 2.7E-02 | -9.933E-03 | 2.581E-03 | 6.543E-04 |
| 6 | 2.388 | -7E-02 | 2E-02 | -1.815E-03 | -6.816E-04 | 1.45E-04 |
| 7 | -10.057 | -4.7E-02 | 8.943E-03 | -8.531E-04 | -1.236E-04 | 2.592E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.109 | printed | Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.125 | mm | 0.12 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glasses is printed with two decimals only, so the focal length is 1 to 3 % off at
  the d line. With full glass values at 940 nm it follows within 0.3 %. The lens is made for 800 to
  1100 nm.
- The paraxial focus lies 0.05 mm behind the last surface with the indices of this table, and 0.10
  mm with full glass values at 940 nm; the patent prints 0.125 mm.
- Misprint corrected: A6 of surface 4 (S3) is -8.605E-03 and A10 of surface 6 (S5) is -6.816E-04.
  The text prints both without the minus sign. With both signs the spot at 27 degrees falls from
  190 to 8 µm, and the image height follows the printed ratio IH/(f tan θ) = 1.034.
- The table was read by an AI from the text of the patent and traced before it was taken.
