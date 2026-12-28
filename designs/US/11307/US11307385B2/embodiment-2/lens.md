# Wide-angle lens, 4 elements, 0.82 mm, f/2.04

- lens: US11307385B2/embodiment-2
- source: US11307385B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.82
- f_number: 2.04
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.82 mm at f/2.04, with a half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3 | 0.387 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.505 | 0.758 | air | asphere |
| 3 | infinity | 0.048 | air | stop |
| 4 | 1.997 | 0.467 | 1.534 / 55.9 | element 2, asphere |
| 5 | 2.398 | 0.047 | air | asphere |
| 6 | 0.612 | 0.52 | 1.544 / 56 | element 3, asphere |
| 7 | -0.465 | -0.237 | air | asphere |
| 8 | infinity | 0.268 | air |  |
| 9 | -1.421 | 0.252 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.909 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -23.591 | 9.6033E-01 | -2.0479E+00 | 3.8572E+00 | -4.8723E+00 | 3.8257E+00 | -1.6323E+00 | 2.7899E-01 |
| 2 | 52.751 | 2.0063E+00 | 1.615E+01 | -2.9197E+02 | 2.3746E+03 | -1.0176E+04 | 2.2559E+04 | -2.0035E+04 |
| 4 | -32.818 | -3.0645E-01 | -3.8694E+00 | -9.4723E+00 | 3.1791E+01 | -1.3654E+03 | 0 | 0 |
| 5 | -10.66 | -5.3189E+00 | 1.157E+01 | -2.3019E+01 | -5.6631E+01 | 5.1078E+02 | -1.2168E+03 | 0 |
| 6 | -6.0078 | -7.4817E-01 | -3.3722E+00 | -4.4766E+00 | 1.9884E+01 | 2.9065E+01 | 0 | 0 |
| 7 | -9.2765 | 3.9044E-01 | -1.4687E+01 | 4.3983E+01 | 5.1225E+01 | -4.3911E+02 | 5.4789E+02 | 0 |
| 9 | -0.20758 | 3.2501E+00 | -7.2681E+01 | 5.1304E+02 | -1.8727E+03 | 3.9568E+03 | -4.8205E+03 | 2.7018E+03 |
| 10 | -15.875 | -1.014E+00 | -1.3245E+00 | 3.2284E+01 | -1.2084E+02 | 2.1073E+02 | -1.8297E+02 | 6.405E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.82 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.9 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.59 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
