# Infrared camera lens, 3 elements, 3.56 mm, f/2

- lens: US12181645B2/embodiment-5
- source: US12181645B2
- example: Embodiment 5, in text.md
- type: infrared camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2
- half_field_deg: 33.3
- wavelength_um: 0.94
- reading: AI

## Description

An infrared camera lens by Jiangxi Lianchuang Electronic Co., Ltd. from the patent "Infrared optical
imaging lens, camera module and driving monitor system". It has 3 elements and six aspheric
surfaces. The focal length is 3.56 mm at f/2, with a half field of 33.3 degrees. It looks at the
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
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.819 | 1.25 | 1.59 / 67 | element 1, asphere |
| 3 | 4.725 | 0.81 | air | asphere |
| 4 | -1.734 | 0.74 | 1.69 / 53.2 | element 2, asphere |
| 5 | -0.929 | 0.06 | air | asphere |
| 6 | 3.684 | 0.5 | 1.69 / 53.2 | element 3, asphere |
| 7 | 1.103 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.52 / 64.2 | plane plate, filter |
| 9 | infinity | 0.28 | air |  |
| 10 | infinity | 0.4 | 1.52 / 64.2 | plane plate |
| 11 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.55E-03 | 4.592E-03 | -7.479E-03 | 8.562E-03 | -3.116E-03 |
| 3 | 0 | 2.7E-02 | 5.471E-03 | 2.3E-02 | -2.6E-02 | 1.4E-02 |
| 4 | -6.218 | -1.79E-01 | -1.4E-02 | 1.1E-02 | 9.8E-02 | -4.8E-02 |
| 5 | -4.098 | -2.43E-01 | 1.94E-01 | -1.68E-01 | 1E-01 | -1.98E-02 |
| 6 | -1.017 | -1.55E-01 | 9E-02 | -2.7E-02 | 3.043E-03 | -5.906E-05 |
| 7 | -7.641 | -8.6E-02 | 3.3E-02 | -7.236E-03 | 5.004E-04 | 3.299E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.107 | printed | Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.125 | mm | 0.12 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glasses is printed with two decimals only, so the focal length is 1 to 3 % off at
  the d line. With full glass values at 940 nm it follows within 0.3 %. The lens is made for 800 to
  1100 nm.
- The paraxial focus lies 0.07 mm behind the last surface with the indices of this table, and 0.10
  mm with full glass values at 940 nm; the patent prints 0.125 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
