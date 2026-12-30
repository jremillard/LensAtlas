# Camera lens, 10 elements, f/3

- lens: US11054615B2/embodiment-5
- source: US11054615B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 3
- half_field_deg: 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
device comprising same". It has 10 elements and 20 aspheric surfaces. The patent prints no focal
length; the table gives 22 mm at f/3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 7.333.
- Half field: 7.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.59896 | 1.5 | 1.5348 / 55.7 | element 1, asphere |
| 2 | 31.43826 | 0.2 | air | asphere |
| 3 | 12.33246 | 0.905 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -49.03059 | 0.255 | air | asphere |
| 5 | -79.19932 | 0.4 | 1.605394 / 28 | element 3, asphere |
| 6 | 12.80874 | 0.351 | air | asphere |
| 7 | 15.7591 | 0.6 | 1.65038 / 22 | element 4, asphere |
| 8 | 21.96386 | 0.294 | air | asphere |
| 9 | 66.96798 | 0.45 | 1.591094 / 31 | element 5, asphere |
| 10 | 13.91766 | 0.275 | air | asphere |
| 11 | 18.11656 | 0.4 | 1.586994 / 33 | element 6, asphere |
| 12 | 4.43677 | 0.383 | air | asphere |
| 13 | 3.78744 | 1.027 | 1.5348 / 55.7 | element 7, asphere |
| 14 | 16.1883 | 0.405 | air | asphere |
| 15 | 46.25496 | 0.4 | 1.581565 / 34 | element 8, asphere |
| 16 | 10.47855 | 2.208 | air | asphere |
| 17 | -15.04802 | 0.5 | 1.5441 / 56.1 | element 9, asphere |
| 18 | 9.40455 | 2.265 | air | asphere |
| 19 | 77.84431 | 0.868 | 1.65038 / 22 | element 10, asphere |
| 20 | -13.31457 | 4.1 | air | asphere |
| 21 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.140438 | -5.3398E-05 | -2.8245E-06 | 7.4115E-08 | -1.2117E-09 |
| 2 | 0.967334 | 4.0655E-05 | 1.6104E-06 | -1.4926E-08 | 8.4682E-09 |
| 3 | -0.354549 | -6.3171E-05 | -3.3197E-06 | 3.2581E-08 | 1.8602E-09 |
| 4 | -0.62062 | 4.9612E-06 | -8.1524E-07 | -1.2664E-07 | -1.2452E-08 |
| 5 | -1 | 2.7678E-05 | 3.6794E-07 | -1.4822E-07 | -1.933E-08 |
| 6 | -1 | -8.4747E-05 | -3.5074E-06 | 6.4683E-08 | 6.231E-08 |
| 7 | 1 | 1.8391E-04 | 1.1398E-05 | 2.4418E-07 | -2.6398E-08 |
| 8 | -1 | -9.7608E-05 | -1.3348E-05 | -8.2953E-07 | -8.3749E-08 |
| 9 | -1 | -1.6383E-04 | -1.2789E-05 | -6.7266E-07 | 2.0837E-07 |
| 10 | 1 | 2.3757E-04 | 8.7349E-06 | -4.4257E-07 | -6.6631E-07 |
| 11 | -1 | -4.8451E-04 | -4.5945E-05 | -5.8895E-06 | -3.6879E-07 |
| 12 | 0.117151 | 1.4622E-04 | -4.984E-05 | 2.6938E-07 | 2.3812E-07 |
| 13 | 0.389771 | 1.1832E-03 | 2.098E-04 | 1.1224E-05 | 4.0772E-06 |
| 14 | 1 | 2.0368E-05 | -4.3128E-05 | -1.5825E-05 | -1.367E-05 |
| 15 | -1 | -1.4885E-03 | -3.0143E-04 | -7.7757E-05 | -1.1494E-05 |
| 16 | 1 | 3.7248E-03 | 3.2019E-04 | -1.8713E-06 | 1.075E-05 |
| 17 | -1 | 2.6151E-03 | 1.2277E-04 | 1.0015E-04 | -7.7799E-05 |
| 18 | 1 | 2.6225E-03 | 5.5522E-04 | 7.3457E-05 | -6.9988E-05 |
| 19 | -1 | -5.2442E-03 | 4.6521E-04 | 6.9692E-05 | -6.5974E-06 |
| 20 | -1 | -5.5986E-03 | 3.3007E-04 | 3.2296E-05 | -1.4471E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.44 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 22 | mm | 0.088 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 22 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 3.
