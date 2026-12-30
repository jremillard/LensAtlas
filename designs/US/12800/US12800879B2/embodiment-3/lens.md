# Wide-angle lens, 8 elements, 2.505 mm, f/1.801

- lens: US12800879B2/embodiment-3
- source: US12800879B2
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.505
- f_number: 1.801
- half_field_deg: 79.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 8
elements and 8 aspheric surfaces. The focal length is 2.505 mm at f/1.801, with a half field of
79.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.144 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.88 | 0.5 | 2.2 / 29.13 | element 1 |
| 2 | 3.082 | 2.844 | air |  |
| 3 | -7.833 | 4 | 1.8446 / 30.49 | element 2, asphere |
| 4 | -4.704 | 0.427 | air | asphere |
| 5 | -2.983 | 0.752 | 1.5017 / 79.53 | element 3, asphere |
| 6 | 22.482 | 0.1 | air | asphere |
| 7 | 12.383 | 5 | 2.0009 / 27.7 | element 4 |
| 8 | 42.757 | 0.1 | air |  |
| 9 | 4.094 | 3.678 | 1.507 / 69.43 | element 5, asphere |
| 10 | -5.392 | 0.1 | air | asphere |
| 11 | 13.847 | 2.233 | 1.4959 / 81.58 | element 6 |
| 12 | -3.566 | 0 | air |  |
| 13 | -3.566 | 4.175 | 1.8569 / 25.47 | element 7 |
| 14 | 24.526 | 0.221 | air |  |
| 15 | 24.222 | 2.902 | 1.7064 / 48.93 | element 8, asphere |
| 16 | -6.418 | 0.5 | air | asphere |
| 17 | infinity | 0.5 | 1.5233 / 54.52 |  |
| 18 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -14.281 | -1.5092E-03 | 3.2514E-05 | 6.7589E-06 | -4.0034E-06 | 6.5918E-07 | -4.9372E-08 | 1.578E-09 |
| 4 | -0.14185 | 5.8538E-03 | -1.4263E-03 | 2.4081E-04 | -2.0301E-05 | 3.1668E-07 | 8.3961E-08 | -4.6585E-09 |
| 5 | -1.3093 | 1.1387E-02 | -5.6786E-03 | 1.848E-03 | -3.6507E-04 | 4.3925E-05 | -2.9448E-06 | 8.4213E-08 |
| 6 | 19.007 | 1.3031E-04 | -1.8034E-03 | 9.3814E-04 | -2.3296E-04 | 3.2577E-05 | -2.4368E-06 | 7.4744E-08 |
| 9 | 0.37806 | -5.7008E-03 | 3.0077E-04 | -1.6883E-04 | 5.1504E-05 | -9.961E-06 | 9.693E-07 | -3.8653E-08 |
| 10 | -1.1565 | 3.3022E-04 | -1.9353E-04 | 5.8647E-05 | -1.9998E-05 | 3.4987E-06 | -3.3425E-07 | 1.3007E-08 |
| 15 | -99 | 3.5634E-03 | 1.8051E-05 | -4.118E-05 | 8.9643E-06 | -1.034E-06 | 6.2087E-08 | -1.5113E-09 |
| 16 | -26.16 | -6.2464E-03 | 2.3632E-03 | -4.4078E-04 | 5.8849E-05 | -4.9779E-06 | 2.3764E-07 | -4.8267E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.505 | mm | 0.01 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Image height 3.967 mm (half of the printed image circle).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
