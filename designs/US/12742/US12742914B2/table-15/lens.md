# Miniature camera lens, 5 elements, 3.607 mm, f/8.26

- lens: US12742914B2/table-15
- source: US12742914B2
- example: Table 15, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 8.26
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.607 mm at f/8.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7297 | 0.8 | 1.543 / 56 | element 1, asphere |
| 2 | -135.7814 | 0.0238 | air | asphere |
| 3 | 10.1288 | 0.23 | 1.657 / 20.4 | element 2, asphere |
| 4 | 3.6614 | 0.2275 | air | asphere |
| 5 | infinity | 0.1 | 1.516 / 64.2 |  |
| 6 | infinity | 0.28 | 1.548 / 30 |  |
| 7 | infinity | 0.02 | 1.529 / 65.4 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 57.7271 | 0.3657 | 1.534 / 55.7 | element 3, asphere |
| 10 | -9.2491 | 0.14 | air | asphere |
| 11 | 14.3492 | 0.45 | 1.647 / 21.5 | element 4, asphere |
| 12 | 4.2353 | 0.2578 | air | asphere |
| 13 | 0.9869 | 0.5201 | 1.534 / 55.7 | element 5, asphere |
| 14 | 0.81 | 0.5288 | air | asphere |
| 15 | infinity | 0.21 | air | stop |
| 16 | infinity | 0.2062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.43782 | -1.9657E-02 | -2.3463E+00 | 9.4107E+01 | -1.7621E+03 | 1.9934E+04 | -1.4964E+05 |
| 2 | 98 | -2.3076E-01 | -2.5501E+00 | 6.2305E+01 | -8.1317E+02 | 7.2304E+03 | -4.623E+04 |
| 3 | -100 | -1.7874E-01 | 5.7308E-01 | -2.4623E+01 | 5.8823E+02 | -7.3171E+03 | 5.6487E+04 |
| 4 | 8.1955 | -1.1543E-01 | 3.8999E+00 | -6.1802E+01 | 6.3162E+02 | -4.3844E+03 | 2.1488E+04 |
| 9 | 98 | 3.0322E-02 | -3.0846E-01 | 2.1044E+00 | -1.328E+01 | 5.6951E+01 | -1.581E+02 |
| 10 | -97.433 | 1.9732E-01 | 6.7725E-01 | -7.1254E+00 | 2.4931E+01 | -5.3766E+01 | 8.2624E+01 |
| 11 | 59.358 | 2.9341E-01 | 4.8772E-01 | -4.2429E+00 | 1.1617E+01 | -2.0113E+01 | 2.4853E+01 |
| 12 | -9.0517 | -3.1146E-01 | 1.8438E+00 | -4.5184E+00 | 6.5693E+00 | -6.4281E+00 | 4.4649E+00 |
| 13 | -3.5763 | -7.4702E-01 | 1.3979E+00 | -1.8939E+00 | 1.77E+00 | -1.1669E+00 | 5.4126E-01 |
| 14 | -1.96132 | -8.3995E-01 | 1.1334E+00 | -1.2618E+00 | 1.0308E+00 | -6.1158E-01 | 2.652E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
