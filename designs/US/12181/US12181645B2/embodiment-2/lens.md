# Infrared camera lens, 3 elements, 3.61 mm, f/2.02

- lens: US12181645B2/embodiment-2
- source: US12181645B2
- example: Embodiment 2, in text.md
- type: infrared camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.02
- half_field_deg: 33.3
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens by Jiangxi Lianchuang Electronic Co., Ltd. from the patent "Infrared optical
imaging lens, camera module and driving monitor system". It has 3 elements and four aspheric
surfaces. The focal length is 3.61 mm at f/2.02, with a half field of 33.3 degrees. It looks at the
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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 2.304 | 1.15 | 1.73 / 54.7 | element 1 |
| 3 | 7.624 | 0.81 | air |  |
| 4 | -2.098 | 1.04 | 1.81 / 40.9 | element 2, asphere |
| 5 | -1.328 | 0.06 | air | asphere |
| 6 | 7.349 | 0.73 | 1.69 / 53.2 | element 3, asphere |
| 7 | 1.911 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.52 / 64.2 | plane plate, filter |
| 9 | infinity | 0.36 | air |  |
| 10 | infinity | 0.4 | 1.52 / 64.2 | plane plate |
| 11 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -3.524 | -7.9E-02 | -1.3E-02 | -4.1E-02 | 7.7E-02 | -2.4E-02 |
| 5 | -3.094 | -8.9E-02 | 2.5E-02 | -4.198E-03 | -1.23E-03 | 1.801E-03 |
| 6 | -200 | -6E-02 | -1.064E-03 | 1.4E-02 | -7.147E-03 | 1.066E-03 |
| 7 | -9.802 | -7.1E-02 | 1.8E-02 | -3.954E-03 | 3.537E-04 | -4.087E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.108 | printed | Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.125 | mm | 0.12 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glasses is printed with two decimals only, so the focal length is 1 to 3 % off at
  the d line. With full glass values at 940 nm it follows within 0.3 %. The lens is made for 800 to
  1100 nm.
- The paraxial focus lies 0.02 mm behind the last surface with the indices of this table, and 0.09
  mm with full glass values at 940 nm; the patent prints 0.125 mm.
- Misprint corrected: the radius of surface 5 (S4) is -1.328 mm, the table prints -1.378. The
  printed ratio of this radius to the thickness of lens 2 is -1.277, which gives -1.328, and only
  then the focal length follows (3.609 mm at 940 nm).
- Misprint corrected: A6 of surface 4 (S3) is -1.3E-02 and A10 of surface 6 (S5) is -7.147E-03.
  The text prints both without the minus sign. With both signs the spot at 27 degrees falls from
  540 to 9 µm, and the image height follows the printed ratio IH/(f tan θ) = 1.043.
- The table was read by an AI from the text of the patent and traced before it was taken.
