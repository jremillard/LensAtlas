# Wide-angle lens, 7 elements, 2.44 mm, f/2.3

- lens: US9952413B2/example-1
- source: US9952413B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.3
- half_field_deg: 55.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.44 mm at f/2.3, with a half field of
55.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1172 | 1.5 | 1.62299 / 58.16 | element 1 |
| 2 | 6.3609 | 1.5657 | air |  |
| 3 | 5.1945 | 1 | 1.61921 / 63.85 | element 2, asphere |
| 4 | 1.7988 | 2.5 | air | asphere |
| 5 | 7.7408 | 2 | 1.7552 / 27.53 | element 3 |
| 6 | -77.3187 | 2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -6.622 | 1.233 | 2.00178 / 19.32 | element 4, asphere |
| 9 | -11.4178 | 0.2 | air | asphere |
| 10 | 12.1554 | 2.1247 | 1.59522 / 67.73 | element 5 |
| 11 | -4.0777 | 0.5968 | air |  |
| 12 | 10.8866 | 2.5 | 1.61881 / 63.85 | element 6, asphere |
| 13 | -3.8432 | 0.2043 | air | asphere |
| 14 | -4.0022 | 1.0218 | 1.92286 / 20.88 | element 7, asphere |
| 15 | -10.0786 | 3.0222 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.7124836 | -6.9797215E-04 | -2.4087837E-04 | -1.6239874E-05 | 4.6097718E-06 | 1.0927984E-06 | -4.5383429E-09 | -2.5471728E-08 |
| 4 | -1.027421136 | -1.2901199E-03 | -3.2590284E-05 | -1.0236271E-05 | -8.5665289E-06 | -1.858639E-06 | -1.0279228E-07 | -2.4824479E-08 |
| 8 | 8.9999932 | 1.3983993E-04 | -3.0656526E-05 | -8.6517785E-05 | 1.9623428E-04 | 6.8792185E-05 | -4.3283078E-05 | 3.3125837E-05 |
| 9 | 2.6827054 | 2.7383483E-05 | 2.0317561E-04 | 1.3739705E-04 | 7.2046052E-05 | 1.9987841E-05 | 2.9432303E-05 | 1.0864921E-05 |
| 12 | -7.9723772 | -7.6351514E-05 | -8.5450142E-05 | 1.5255919E-05 | 1.0415505E-05 | 2.813933E-06 | 7.7898782E-07 | 1.7539824E-07 |
| 13 | -1.7346783 | 9.94296E-05 | 5.2344454E-04 | 1.3429253E-04 | -1.5205173E-05 | -7.9511004E-06 | -1.1787152E-07 | 1.8046883E-07 |
| 14 | -0.67553365 | 1.63262E-03 | 1.5506045E-04 | 5.9771037E-05 | 1.3974466E-05 | 3.9283222E-06 | -5.3846826E-07 | -1.5374489E-07 |
| 15 | 5.2989161 | 2.0581332E-03 | 6.6793276E-04 | 8.990819E-05 | -6.76054E-06 | -7.9899035E-06 | 4.4767828E-06 | 1.0349923E-06 |

| surface | A10 |
|---|---|
| 3 | 1.1012681E-09 |
| 4 | -3.7808581E-09 |
| 8 | 1.1038598E-04 |
| 9 | 4.4723238E-06 |
| 12 | 7.1702753E-08 |
| 13 | 1.0812656E-08 |
| 14 | -8.7888705E-08 |
| 15 | 7.4565929E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
