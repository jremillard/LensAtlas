# Miniature camera lens, 6 elements, 3.91 mm, f/1.69

- lens: US10859796B2/embodiment-8
- source: US10859796B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.91 mm at f/1.69.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4117 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.05.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6885 | 0.8188 | 1.62 / 63.5 | element 1, asphere |
| 2 | 5.5388 | 0.0687 | air | asphere |
| 3 | 4.6702 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.8039 | 0.3997 | air | asphere |
| 5 | 18.2932 | 0.4687 | 1.55 / 56.1 | element 3, asphere |
| 6 | 15.0388 | 0.3468 | air | asphere |
| 7 | -12.0349 | 0.5545 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.6349 | 0.03 | air | asphere |
| 9 | -14.3403 | 0.3521 | 1.65 / 23.5 | element 5, asphere |
| 10 | -9.9998 | 0.0827 | air | asphere |
| 11 | 7.182 | 0.33 | 1.54 / 55.7 | element 6, asphere |
| 12 | 1.2409 | 0.5107 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6184 | 6.1837E-02 | -2.9733E-04 | -3.0053E-02 | 5.5907E-02 | -5.9103E-02 | 3.0432E-02 | -6.7809E-03 |
| 2 | -46.6299 | -1.2415E-01 | 1.779E-01 | -1.4983E-01 | 1.0919E-01 | -1.2135E-01 | 8.9936E-02 | -2.645E-02 |
| 3 | -21.7354 | -1.7685E-01 | 3.5182E-01 | -2.0997E-01 | 6.6223E-02 | -1.1206E-01 | 1.6445E-01 | -7.0782E-02 |
| 4 | -15.3635 | 1.8047E-02 | 1.7774E-01 | -1.0651E-01 | 1.5061E-01 | -3.2325E-01 | 4.0698E-01 | -1.5425E-01 |
| 5 | -5.3437 | -1.2481E-01 | -1.9806E-02 | 6.0802E-02 | -1.3055E-01 | 2.063E-01 | -2.2318E-01 | 1.2821E-01 |
| 6 | -69.8175 | -8.5553E-02 | -2.4181E-02 | -3.2193E-02 | 3.659E-02 | -1.987E-03 | -1.5447E-02 | 9.8993E-03 |
| 7 | -41.1804 | 3.4535E-02 | -1.3846E-02 | -4.7239E-03 | -7.2329E-02 | 8.6801E-02 | -4.3572E-02 | 8.4484E-03 |
| 8 | -8.7265 | -5.5323E-02 | 1.0516E-01 | -1.4195E-01 | 1.0406E-01 | -3.962E-02 | 6.8561E-03 | -3.7311E-04 |
| 9 | -25.3335 | 8.4168E-02 | -1.518E-01 | -2.5127E-02 | 9.2761E-02 | -4.6599E-02 | 9.9491E-03 | -8.0889E-04 |
| 10 | -4.752 | 1.9624E-01 | -3.4144E-01 | 2.0476E-01 | -6.6321E-02 | 1.2664E-02 | -1.3195E-03 | 5.5601E-05 |
| 11 | -43.8503 | -1.8011E-01 | 1.4125E-02 | 4.4682E-02 | -2.1922E-02 | 4.5761E-03 | -4.5554E-04 | 1.7374E-05 |
| 12 | -6.6358 | -1.7873E-01 | 1.0995E-01 | -4.2208E-02 | 9.9545E-03 | -1.4527E-03 | 1.212E-04 | -4.3871E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.92813). The
  patent means something else, or the number was misread.
- Misprint corrected: A16 of surface 2 is -2.645E-02 here, the patent prints -0.2645; A14 of surface
  7 is -4.3572E-02 here, the patent prints 0.043572. As printed, real rays do not come together;
  with the corrected values they do over most of the field, and the other embodiments have the same
  sign and size there.
