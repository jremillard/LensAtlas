# Miniature camera lens, 5 elements, 4.478 mm, f/1.71

- lens: US8908289B2/example-12
- source: US8908289B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.478
- f_number: 1.71
- half_field_deg: 26.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.478 mm at
f/1.71, with a half field of 26.45 degrees.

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
- Half field: 26.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.9151 | 0.4 | 1.4781 / 59 | element 1, asphere |
| 2 | 3.5133 | 0.2 | air | asphere |
| 3 | 1.639 | 1.451 | 1.4714 / 76.6 | element 2, asphere |
| 4 | -6.7179 | 0.25 | air | asphere |
| 5 | infinity | 0.415 | air | stop |
| 6 | -2.2746 | 0.746 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -5.2358 | 0.426 | air | asphere |
| 8 | 1.427 | 0.458 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 1.7514 | 0.567 | air | asphere |
| 10 | 2.0746 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.3911 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.9998163 | 0 | 2.650503E-02 | 0 | -3.270837E-03 | 0 | 1.967224E-03 | 0 |
| 2 | -0.0508058 | 0 | 8.867462E-03 | 0 | 1.421405E-02 | 0 | 1.411518E-03 | 0 |
| 3 | -0.5737386 | -3.373727E-03 | -2.241915E-02 | -1.739734E-03 | 8.690515E-03 | 5.330798E-03 | -1.188336E-02 | -8.629693E-05 |
| 4 | -1.000009 | -5.840837E-03 | -2.424666E-02 | -1.134977E-02 | 4.538245E-03 | 4.060084E-03 | 8.225464E-04 | -1.068835E-03 |
| 6 | -0.6346783 | 0 | -5.67357E-02 | 0 | 6.224819E-02 | 0 | -1.939603E-02 | 0 |
| 7 | -0.3999957 | 0 | -1.237392E-01 | 0 | 1.458603E-01 | 0 | -1.055094E-01 | 0 |
| 8 | -0.6569196 | 0 | -1.322035E-01 | 0 | 4.766093E-02 | 0 | -2.190906E-02 | 0 |
| 9 | -0.9148676 | 0 | -4.586282E-02 | 0 | 5.053016E-04 | 0 | 5.84379E-04 | 0 |
| 10 | -11.18019 | 0 | -1.150474E-01 | 0 | 3.127311E-02 | 0 | 2.086232E-03 | 0 |
| 11 | -6.483391 | 0 | -7.450065E-02 | 0 | 1.222719E-02 | 0 | -4.242155E-04 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -5.997777E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -7.341323E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.519245E-02 | -1.012525E-03 | -1.097409E-02 | 4.796063E-05 | 3.794206E-03 | 2.990946E-04 | -6.739258E-04 |
| 4 | -1.51444E-03 | 1.505388E-03 | 7.96728E-04 | -6.822566E-04 | -1.243065E-03 | 7.546759E-04 | 0 |
| 6 | 1.787406E-03 | 0 | 9.181866E-04 | 0 | 7.640397E-03 | 0 | -6.560572E-03 |
| 7 | 7.011924E-02 | 0 | -2.733026E-02 | 0 | 5.374008E-03 | 0 | -4.454437E-04 |
| 8 | 3.5679E-03 | 0 | 2.730962E-04 | 0 | -1.110449E-04 | 0 | -1.172026E-05 |
| 9 | -4.116363E-04 | 0 | -3.272174E-04 | 0 | 2.102485E-04 | 0 | -4.016296E-05 |
| 10 | -1.344912E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -4.442124E-05 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.478 | mm | 0.0179 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
