# Miniature camera lens, 5 elements, 4.549 mm, f/2.88

- lens: US8659838B2/example-4
- source: US8659838B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.549
- f_number: 2.88
- half_field_deg: 37.602
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device provided with image pickup lens, and mobile terminal provided with image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.549 mm at f/2.88, with a
half field of 37.602 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.602 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.035 | 0.74 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -17.714 | 0.05 | air | asphere |
| 4 | 6.907 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 2.092 | 0.488 | air | asphere |
| 6 | -24.385 | 0.748 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -3.666 | 0.434 | air | asphere |
| 8 | -2.349 | 0.716 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.231 | 0.59 | air | asphere |
| 10 | -16.054 | 0.45 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 1.55 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.33237 | 3.4378E-03 | 3.8374E-03 | -3.532E-03 | 6.4216E-03 | 1.0336E-02 | -9.8057E-03 |
| 3 | -30 | 3.9813E-02 | -1.6793E-03 | 1.6248E-02 | 1.2872E-02 | -7.6262E-04 | -6.0888E-03 |
| 4 | -1.9269 | -4.1546E-02 | 3.6E-02 | -1.4197E-03 | -1.3368E-03 | -1.8049E-03 | -1.4206E-03 |
| 5 | -6.492 | 1.6004E-02 | 2.7946E-02 | -1.017E-02 | 8.7064E-04 | -1.4371E-03 | 8.7548E-04 |
| 6 | -30 | -2.6372E-02 | -1.285E-03 | 8.6676E-03 | 2.0735E-03 | 3.347E-04 | -5.0924E-04 |
| 7 | 1.138 | -1.4195E-02 | -4.0305E-03 | -1.3371E-04 | 7.9556E-04 | 2.8981E-04 | 8.3163E-05 |
| 8 | -0.055814 | 1.4907E-02 | 1.1162E-03 | 6.5121E-04 | -2.7243E-04 | -3.9159E-05 | 2.8576E-05 |
| 9 | -3.09 | -4.2743E-02 | 1.8426E-02 | -2.2844E-03 | 1.1276E-04 | -1.3921E-05 | 4.8328E-06 |
| 10 | 22.413 | -4.6008E-02 | 7.2016E-03 | -1.5438E-04 | -1.1167E-04 | 2.4325E-05 | -1.589E-06 |
| 11 | -7.4294 | -3.4065E-02 | 6.2038E-03 | -9.1923E-04 | 7.4308E-05 | -3.1095E-06 | 6.1432E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.549 | mm | 0.0182 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.149 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih | image height of the chief ray, magnitude | 37.602 deg | 3.528 | mm | 0.0706 | printed | "y max" under Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11: the text gives A4 as "-3.40656-002", a broken exponent. All other terms have four
  decimals, so it is -3.4065e-002; the picture is only sharp with it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
