# Wide-angle lens, 6 elements, 1.65 mm, f/2.44

- lens: US11822058B2/example-4
- source: US11822058B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- f_number: 2.44
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.65 mm at f/2.44, with a half field of 70
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.5875 | 0.2676 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.9594 | 0.4499 | air | asphere |
| 3 | 4.5458 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 4 | 6.5793 | 0.0529 | air | asphere |
| 5 | infinity | -0.0329 | air | stop |
| 6 | 6.2951 | 0.4023 | 1.535 / 55.69 | element 3, asphere |
| 7 | -1.3361 | 0.02 | air | asphere |
| 8 | 1.5672 | 0.5185 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.7466 | 0.1818 | air | asphere |
| 10 | -1.5182 | 0.2847 | 1.661 / 20.37 | element 5, asphere |
| 11 | 37.9382 | 0.2877 | air | asphere |
| 12 | 2.3197 | 0.5969 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.9383 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.345216E-02 | -5.450862E-02 | 4.242581E-02 | -7.315434E-03 | -6.569653E-03 | 2.117053E-03 | 4.470033E-04 |
| 2 | 0 | 9.628096E-02 | 1.102575E+00 | -4.526281E+00 | 8.557244E+00 | 9.701503E+00 | -4.023139E+01 | 8.669822E+00 |
| 3 | 0 | -7.522911E-01 | -1.675847E+00 | 4.159393E+00 | -6.005637E+00 | -1.684052E+01 | 5.241655E+01 | -3.265422E+00 |
| 4 | 0 | -5.143429E-01 | -1.382062E-01 | 4.747769E-01 | 7.178747E+00 | -3.374246E+01 | 2.398595E+01 | 6.22537E+01 |
| 6 | 0 | 3.134858E-01 | 8.272075E-01 | -1.042191E+00 | -3.140778E+00 | 4.939804E+00 | 8.115706E+00 | -6.968896E+00 |
| 7 | 0 | 8.122856E-02 | -1.297804E-01 | 1.915831E+00 | -2.022732E+00 | -2.51716E+00 | -6.449434E+00 | 3.033493E+01 |
| 8 | 0 | -5.026316E-04 | 6.361957E-01 | -5.699068E+00 | 3.025462E+01 | -8.176396E+01 | 1.101365E+02 | -6.07946E+01 |
| 9 | 0 | 1.067815E-01 | -2.747749E-01 | 1.884153E+00 | -1.521687E-01 | -5.524559E+00 | 1.092904E+01 | -1.07645E+01 |
| 10 | 0 | 2.093177E-01 | 3.308405E-01 | -5.857396E+00 | 2.67601E+01 | -6.175589E+01 | 6.779831E+01 | -2.917363E+01 |
| 11 | 0 | 2.830047E-01 | 3.19604E-01 | -1.481587E+00 | 3.253907E+00 | -5.36899E+00 | 4.883275E+00 | -1.711509E+00 |
| 12 | 0 | -4.184116E-01 | 7.214858E-01 | -1.288519E+00 | 1.666974E+00 | -1.297753E+00 | 5.300873E-01 | -8.654024E-02 |
| 13 | 0 | -3.247362E-01 | 2.613062E-01 | -2.295418E-01 | 1.243583E-01 | -3.420588E-02 | 1.588775E-03 | 7.266033E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
