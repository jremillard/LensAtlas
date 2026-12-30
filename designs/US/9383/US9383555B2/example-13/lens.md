# Camera lens, 6 elements, 4.64 mm

- lens: US9383555B2/example-13
- source: US9383555B2
- example: Example 13, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.64 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.034 | 1.00005 | 1.5168 / 64.2 | element 1 |
| 2 | 3.1433 | 1.7401 | air |  |
| 3 | 8.7797 | 3.7 | 1.804 / 46.6 | element 2 |
| 4 | -5.3977 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -5.1254 | 0.7 | 1.614 / 25.5 | element 3, asphere |
| 7 | 6.3925 | 0.15 | air | asphere |
| 8 | 3.9735 | 2.48985 | 1.511 / 55.2 | element 4, asphere |
| 9 | -3.9427 | 0.2 | air |  |
| 10 | 50.4014 | 1.80007 | 1.511 / 55.2 | element 5, asphere |
| 11 | -12.8445 | 0.6 | air | asphere |
| 12 | -10.381 | 0.70002 | 1.614 / 25.5 | element 6, asphere |
| 13 | -300.021 | 2.9 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.12603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.8737164E-03 | -1.813535E-03 | 6.5475083E-04 | -6.7213841E-04 | -1.0170421E-04 | 5.84314E-05 | 4.3849473E-08 | 3.9526003E-06 |
| 7 | -1 | 2.792064E-03 | -1.7457556E-03 | -3.1385275E-03 | 6.6751302E-04 | 3.8456395E-04 | -1.5544188E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | 2.0403883E-03 | -5.8328022E-03 | 7.2045578E-04 | -1.448812E-04 | -3.103593E-05 | 5.1926396E-05 | 1.8758081E-05 | -6.8379671E-06 |
| 10 | -1 | 1.0817327E-03 | 3.3856758E-03 | -1.9121692E-05 | -2.5047474E-04 | -6.4197725E-05 | 3.5909333E-05 | 0 | 0 |
| 11 | -1 | -2.8442848E-03 | 9.1241463E-03 | 1.3037685E-03 | -2.1372721E-03 | -9.1333892E-04 | 3.6108992E-04 | 0 | 0 |
| 12 | -1 | -1.4577508E-02 | 1.6448269E-02 | -5.3711862E-03 | -1.5509112E-03 | -1.6848553E-04 | 1.7698934E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
