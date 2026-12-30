# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-9
- source: US9383555B2
- example: Example 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.63 mm.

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
| 1 | -16.3898 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.2332 | 1.70769 | air |  |
| 3 | 9.1787 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.5515 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -4.6887 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.9776 | 0.15 | air | asphere |
| 8 | 3.8181 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -3.837 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -11.7003 | 0.6 | air | asphere |
| 12 | -10.8067 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.41381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.0849026E-03 | -1.1161414E-03 | 4.1199411E-04 | -8.449101E-04 | -1.6439126E-04 | 3.5292725E-05 | 1.4339604E-05 | 8.1339637E-06 |
| 7 | -1 | 3.8823009E-03 | -1.3661888E-03 | -2.974652E-03 | 6.6917489E-04 | 2.4382636E-04 | -2.6634264E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -1.4179684E-04 | -6.3770267E-03 | 4.2527663E-04 | -2.4507134E-04 | -7.2971234E-05 | 2.0150563E-05 | 2.0998427E-06 | -1.7086546E-05 |
| 10 | -1 | 1.4843454E-03 | 4.1513434E-03 | 2.7517207E-04 | -1.6896413E-04 | -4.6235487E-05 | 7.4795422E-05 | 0 | 0 |
| 11 | -1 | -4.0326765E-03 | 8.792726E-03 | 1.1829809E-03 | -2.1535396E-03 | -8.9978097E-04 | 3.7021554E-04 | 0 | 0 |
| 12 | -1 | -1.7022207E-02 | 1.5648395E-02 | -5.5649359E-03 | -1.6458331E-03 | -2.2883928E-04 | 1.3067762E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
