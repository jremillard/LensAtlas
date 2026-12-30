# Camera lens, 7 elements

- lens: US12461338B2/table-5
- source: US12461338B2
- example: Table 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 7
elements and 2 aspheric surfaces. The patent prints no focal length; the table gives 1.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.53 | 1.65 | 1.773 / 50 | element 1 |
| 2 | 5.812 | 3.116 | air |  |
| 3 | 19.6 | 1.057 | 1.744 / 45 | element 2 |
| 4 | 3.274 | 4.051 | air |  |
| 5 | -5.482 | 2.7 | 1.593 / 69 | element 3 |
| 6 | -8.819 | 0.204 | air |  |
| 7 | 6.653 | 2.7 | 1.808 / 23 | element 4 |
| 8 | -19 | 0.607 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 6.319 | 1.617 | 1.744 / 45 | element 5 |
| 11 | -3.952 | 0 | air |  |
| 12 | -3.952 | 0.7 | 1.986 / 16 | element 6 |
| 13 | 10.239 | 1.251 | air |  |
| 14 | 5.267 | 1.828 | 1.583 / 59 | element 7, asphere |
| 15 | -11.497 | -0.087 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64 |  |
| 17 | infinity | 1.5 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64 |  |
| 19 | infinity | 1.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.690747 | -1.9479E-03 | 2.54E-04 | -3.13E-05 |
| 15 | -66.635719 | -2.0887E-03 | 6.922E-04 | -5.23E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.29 | mm | 0.036 | printed | last thickness of the lens table in text.md |
| f_element1 | focal length of element 1 in air |  | -12.4413 | mm | 0.0995 | printed | lens table of Table 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.4293 | mm | 0.0434 | printed | lens table of Table 5 in text.md |
| f_element3 | focal length of element 3 in air |  | -35.2702 | mm | 0.282 | printed | lens table of Table 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.8224 | mm | 0.0226 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -34.9616). The patent means something else, or the number was misread.
- Focal length: 1.82 mm follows from the table.
