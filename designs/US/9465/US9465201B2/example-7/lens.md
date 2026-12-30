# Camera lens, 6 elements, 10.654 mm

- lens: US9465201B2/example-7
- source: US9465201B2
- example: Example 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.654
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 10.654 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8215 | 1.7 | 1.48749 / 70.2 | element 1 |
| 2 | 5.6874 | 1.99 | air |  |
| 3 | 5.9766 | 2.62 | 1.88441 / 37.28 | element 2, asphere |
| 4 | 72.0497 | 0.1 | air | asphere |
| 5 | infinity | 1.66 | air | stop |
| 6 | -7.7649 | 0.75 | 2.154 / 17.2 | element 3, asphere |
| 7 | 10.4288 | 1.05 | air | asphere |
| 8 | 82.1513 | 2.44 | 1.788 / 47.4 | element 4 |
| 9 | -6.1533 | 0.2 | air |  |
| 10 | 11.1776 | 2.53 | 1.883 / 40.8 | element 5 |
| 11 | -21.5066 | 1.27 | air |  |
| 12 | -7.4004 | 0.99 | 1.54814 / 45.8 | element 6 |
| 13 | 33.2633 | 3.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.1252394 | -1.1195845E-03 | 1.8411581E-03 | -9.2037594E-04 | -9.5871814E-04 | 1.3308295E-03 | -6.3927134E-04 | 1.4132573E-04 |
| 4 | -10.9956411 | -1.8781744E-03 | 4.4187676E-03 | -1.4866119E-03 | -1.027532E-03 | 1.4165232E-03 | -6.3430044E-04 | 1.3029139E-04 |
| 6 | 1.4496508 | -1.7152531E-03 | -3.1469481E-04 | -1.3221171E-04 | -6.1295268E-04 | -2.5422754E-04 | 6.0987875E-04 | -2.8657696E-04 |
| 7 | -3.8613231 | -1.2484184E-03 | -2.9012815E-04 | -6.4327112E-04 | -2.7881716E-04 | 2.5682385E-04 | 2.6031538E-05 | -4.5344653E-05 |

| surface | A10 |
|---|---|
| 3 | -1.2238915E-05 |
| 4 | -1.0617571E-05 |
| 6 | 4.3797617E-05 |
| 7 | 8.2265111E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.654 | mm | 0.0426 | printed | lens table of Example 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -39.822 | mm | 0.319 | printed | lens table of Example 7 in text.md |
| f_element3 | focal length of element 3 in air |  | -3.722 | mm | 0.0298 | printed | lens table of Example 7 in text.md |
| f_element6 | focal length of element 6 in air |  | -10.893 | mm | 0.0871 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -3.7736). The patent means something else, or the number was misread.
