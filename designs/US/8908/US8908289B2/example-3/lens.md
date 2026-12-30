# Miniature camera lens, 5 elements, 4.077 mm, f/1.83

- lens: US8908289B2/example-3
- source: US8908289B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.077
- f_number: 1.83
- half_field_deg: 28.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.077 mm at
f/1.83, with a half field of 28.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.2892 | 0.5 | 1.5339 / 56 | element 1, asphere |
| 2 | -17.9346 | 0.1 | air | asphere |
| 3 | 2.0103 | 1.311 | 1.5311 / 55.3 | element 2, asphere |
| 4 | -42.2797 | 0.25 | air | asphere |
| 5 | infinity | 0.261 | air | stop |
| 6 | -1.8005 | 0.75 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -4.1309 | 0.421 | air | asphere |
| 8 | 1.5588 | 0.618 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 2.1414 | 0.55 | air | asphere |
| 10 | 1.6303 | 0.5 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.4423 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.569959 | 0 | 1.307924E-02 | 0 | -2.240533E-03 | 0 | 5.268908E-05 | 0 |
| 2 | -2.195278 | 0 | 1.069621E-02 | 0 | -6.353668E-04 | 0 | -6.425006E-04 | 0 |
| 3 | -0.2140665 | -7.71908E-03 | 7.459175E-03 | -1.048332E-02 | 9.932959E-04 | 2.65609E-03 | -8.729591E-03 | 3.551581E-04 |
| 4 | 21.8152 | -1.234242E-02 | -1.405172E-02 | -2.379714E-02 | -5.468667E-03 | 2.392662E-03 | 2.835677E-03 | 1.008447E-03 |
| 6 | -0.2999322 | 0 | -6.218916E-02 | 0 | 4.884543E-02 | 0 | -1.072817E-02 | 0 |
| 7 | 0.858604 | 0 | -1.216176E-01 | 0 | 1.462762E-01 | 0 | -1.087527E-01 | 0 |
| 8 | -0.4524861 | 0 | -1.214662E-01 | 0 | 5.167571E-02 | 0 | -1.870017E-02 | 0 |
| 9 | -0.8699847 | 0 | -4.230403E-02 | 0 | 1.064061E-02 | 0 | 5.324833E-04 | 0 |
| 10 | -4.063614 | 0 | -6.958217E-02 | 0 | 1.035763E-02 | 0 | 1.748304E-03 | 0 |
| 11 | -4.416586 | 0 | -3.973362E-02 | 0 | -1.128416E-03 | 0 | 1.618204E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.171679E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6.384371E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.078215E-02 | -6.774913E-04 | -7.150484E-03 | -7.163043E-05 | 2.171119E-03 | 1.15038E-04 | -3.953639E-04 |
| 4 | -6.671577E-04 | 4.842607E-04 | -2.941906E-04 | -1.006242E-03 | -8.761286E-04 | 7.945185E-04 | 0 |
| 6 | 1.341251E-02 | 0 | 2.775216E-03 | 0 | 9.189144E-04 | 0 | -9.332501E-03 |
| 7 | 6.945107E-02 | 0 | -2.546405E-02 | 0 | 6.697598E-03 | 0 | -1.552783E-03 |
| 8 | 2.861969E-03 | 0 | 1.226838E-05 | 0 | -8.582969E-05 | 0 | 7.092426E-06 |
| 9 | -4.349059E-04 | 0 | -4.34406E-04 | 0 | 1.761149E-04 | 0 | -1.947494E-05 |
| 10 | -3.775779E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.443459E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.077 | mm | 0.0163 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
