# Miniature camera lens, 6 elements, 2.51 mm, f/1.95

- lens: US9541732B2/example-1
- source: US9541732B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.51
- f_number: 1.95
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.51 mm at f/1.95, with a half field of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1903 | 0.4184 | 1.544 / 55.9 | element 1, asphere |
| 2 | -90.2819 | 0.06 | air | asphere |
| 3 | infinity | 0.0186 | air | stop |
| 4 | 36.9907 | 0.17 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.3473 | 0.1081 | air | asphere |
| 6 | 6.985 | 0.49 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.4005 | 0.077 | air | asphere |
| 8 | 99.5266 | 0.1749 | 1.65 / 21.4 | element 4, asphere |
| 9 | -99.0472 | 0.2012 | air | asphere |
| 10 | 88.2882 | 0.4997 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9316 | 0.2069 | air | asphere |
| 12 | -1.4559 | 0.1809 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.2636 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.64792572 | 2.8203772E-02 | 5.8910419E-02 | -1.7879513E-01 | 2.5612399E-01 | -3.40305E-01 | 0 | 0 |
| 2 | 9479.5184 | 5.9899162E-02 | -9.8075302E-02 | 1.6444667E-01 | -4.1216827E-01 | 2.8278734E-01 | 0 | 0 |
| 4 | 2774.2255 | 1.0285113E-01 | 9.1544585E-02 | -1.9913176E-01 | 6.7842274E-02 | 5.7959563E-01 | 0 | 0 |
| 5 | -2.7893827 | 1.0284007E-01 | 2.4077372E-01 | 2.0245749E-01 | -1.945753E+00 | 4.0527287E+00 | 0 | 0 |
| 6 | 109.9663 | -1.505787E-01 | -1.9784138E-01 | 3.6592E-01 | -9.7471536E-01 | -1.7098358E+00 | 0 | 0 |
| 7 | 185.21709 | -2.167701E-01 | -2.1074487E-01 | 8.8975027E-02 | -6.9547601E-01 | -1.6501388E-01 | 0 | 0 |
| 8 | 8800.3421 | -4.3063913E-01 | -3.5136197E-01 | 2.6625323E-01 | 8.552563E-02 | -1.2425585E+00 | 0 | 0 |
| 9 | -11688.68 | -3.8398251E-01 | -1.4595329E-01 | 9.2121788E-02 | 1.3811854E-01 | -2.7146665E-01 | 0 | 0 |
| 10 | -133205.44 | -1.2737507E-01 | -2.5125415E-01 | 1.6261524E+00 | -5.4370026E+00 | 9.0218397E+00 | -7.6639312E+00 | 2.0907358E+00 |
| 11 | -5.0458503 | -1.6515105E-01 | 1.944951E-02 | 5.9778785E-01 | -5.9922674E-01 | -1.644325E-01 | 3.6303908E-01 | -1.0627777E-01 |
| 12 | -2.5237781 | -5.6866581E-01 | 7.4723635E-01 | -7.1023498E-01 | 2.6199286E-01 | 5.6037545E-02 | 7.2432743E-02 | -8.2368651E-02 |
| 13 | -14.032976 | -2.9180975E-01 | 3.6475182E-01 | -3.1727123E-01 | 1.6973976E-01 | -6.2203415E-02 | 1.4910847E-02 | -1.6781164E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.56 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
