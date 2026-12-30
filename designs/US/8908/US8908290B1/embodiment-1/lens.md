# Wide-angle lens, 6 elements, 4.06 mm, f/2

- lens: US8908290B1/embodiment-1
- source: US8908290B1
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2
- half_field_deg: 45.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.06 mm at f/2, with a half field of 45.7 degrees.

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
- Half field: 45.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 3.2 | 0.398 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.719 | 0.149 | air | asphere |
| 4 | 2.207 | 0.38 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.539 | 0.254 | air | asphere |
| 6 | 6.116 | 0.923 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.721 | 0.475 | air | asphere |
| 8 | -0.812 | 0.394 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.746 | 0.05 | air | asphere |
| 10 | 2.655 | 0.865 | 1.544 / 55.9 | element 5, asphere |
| 11 | -5.179 | 0.06 | air | asphere |
| 12 | 1.421 | 0.545 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.16 | 1.2 | air | asphere |
| 14 | infinity | 0.375 | 1.517 / 64.2 |  |
| 15 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1144 | -2.0834E-02 | 1.2558E-02 | 3.6151E-02 | -1.3596E-01 | 1.3331E-01 | -4.6821E-02 |
| 3 | -1.0513 | -9.2928E-02 | 4.8888E-02 | -3.7445E-02 | -9.6573E-03 | 7.74E-03 | -1.7595E-03 |
| 4 | -4.4327 | -6.6655E-02 | 4.002E-02 | -2.0628E-02 | -4.0984E-02 | 4.1669E-02 | -1.5903E-02 |
| 5 | -4.3244 | -2.3987E-02 | -3.1049E-03 | 1.0888E-02 | -2.3406E-02 | 1.3295E-02 | -3.2276E-03 |
| 6 | -0.21236 | -3.22E-02 | -4.6754E-03 | 1.174E-02 | -2.5209E-02 | 1.1029E-02 | -1.2511E-03 |
| 7 | 4.0652 | -1.7052E-02 | -1.8263E-02 | -7.405E-03 | 2.2359E-02 | -1.3812E-02 | 2.7955E-03 |
| 8 | -1.3509 | 2.3182E-01 | -4.2135E-01 | 4.2454E-01 | -2.2083E-01 | 5.8851E-02 | -6.4453E-03 |
| 9 | -1.6264 | 5.5705E-02 | -1.0586E-01 | 8.7736E-02 | -3.1551E-02 | 5.3648E-03 | -3.5657E-04 |
| 10 | -13.564 | 9.3293E-03 | 2.3567E-03 | -3.4171E-03 | 9.0828E-04 | -1.2427E-04 | 6.6753E-06 |
| 11 | -8.8205 | 5.5196E-02 | -1.2027E-02 | -7.4326E-05 | 3.6704E-04 | -5.4319E-05 | 2.5412E-06 |
| 12 | -2.4409 | -4.4831E-02 | -6.2553E-03 | 3.7667E-03 | -5.4845E-04 | 3.4249E-05 | -7.9687E-07 |
| 13 | -1.8131 | -7.1533E-02 | 1.351E-02 | -1.5594E-03 | 1.1445E-04 | -4.9912E-06 | 9.6113E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
