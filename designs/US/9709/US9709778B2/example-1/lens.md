# Wide-angle lens, 9 elements, 5.74 mm, f/2.2

- lens: US9709778B2/example-1
- source: US9709778B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 2.2
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 9 elements and 2 aspheric surfaces. The focal length is 5.74
mm at f/2.2, with a half field of 45.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7182 | 2.1 | 1.85026 / 32.27 | element 1 |
| 2 | 3.7838 | 1.5112 | air |  |
| 3 | 16.1324 | 0.8 | 1.497 / 81.54 | element 2 |
| 4 | 5.1165 | 2.4119 | air |  |
| 5 | 19.8551 | 2.8 | 1.902 / 25.1 | element 3, asphere |
| 6 | -14.203 | 0.166 | air | asphere |
| 7 | -11.797 | 3 | 1.53172 / 48.84 | element 4 |
| 8 | 8.032 | 0.4998 | air |  |
| 9 | infinity | 0.4 | air |  |
| 10 | 8.2024 | 3.2 | 1.497 / 81.54 | element 5 |
| 11 | -8.2024 | 0.1 | air |  |
| 12 | -1721.5094 | 3.7326 | 1.497 / 81.54 | element 6 |
| 13 | -4.9157 | 0.8 | 1.85026 / 32.27 | element 7 |
| 14 | -10.0109 | 0.798 | air |  |
| 15 | 17.264 | 4.012 | 1.497 / 81.54 | element 8 |
| 16 | -6.2223 | 2.1999 | 1.83481 / 42.71 | element 9 |
| 17 | -11.4804 | 0.6025 | air |  |
| 18 | infinity | 0.964 | 1.51633 / 64.14 |  |
| 19 | infinity | 8.4274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -62.350889 | 9.6949517E-04 | -3.2954332E-05 | 1.1950989E-06 | 1.1327541E-07 |
| 6 | 7.9874619 | -5.2068302E-05 | 3.1563654E-05 | -3.1738709E-06 | 2.7159277E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.67 | mm | 0.0387 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K: the patent prints KA, which is K + 1.
