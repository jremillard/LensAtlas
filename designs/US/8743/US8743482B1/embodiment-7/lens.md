# Miniature camera lens, 6 elements, 3.93 mm, f/2.3

- lens: US8743482B1/embodiment-7
- source: US8743482B1
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.3
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.93 mm at f/2.3, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.234 | air | stop |
| 2 | 1.559 | 0.558 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.488 | 0.269 | air | asphere |
| 4 | -2.157 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | -7.685 | 0.153 | air | asphere |
| 6 | 3.931 | 0.52 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.153 | 0.356 | air | asphere |
| 8 | -1.938 | 0.408 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.138 | 0.242 | air | asphere |
| 10 | -1.287 | 0.324 | 1.632 / 23.4 | element 5, asphere |
| 11 | -1.619 | 0.03 | air | asphere |
| 12 | 2.416 | 1.065 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.435 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.017777 | -5.5378E-03 | 2.2755E-02 | -5.3653E-02 | -6.4636E-03 | 7.1448E-02 | -8.1454E-02 | 0 |
| 3 | 2.5651 | -3.9323E-02 | 7.2467E-03 | -7.8343E-02 | -1.6917E-02 | 4.2921E-02 | -2.3617E-02 | 0 |
| 4 | -9.6913 | -2.6633E-02 | 1.2884E-01 | -8.9929E-02 | -1.1774E-01 | 2.1528E-01 | -6.9862E-02 | 0 |
| 5 | 3 | 3.7936E-02 | 1.1367E-01 | 2.9376E-02 | -1.9857E-01 | 2.4028E-01 | -6.8907E-02 | 0 |
| 6 | 0.13373 | -1.4334E-01 | 2.1603E-02 | -1.6836E-03 | -1.0185E-01 | 3.9449E-02 | 3.6964E-03 | 0 |
| 7 | -30 | -5.4874E-02 | -4.3615E-02 | -1.956E-02 | -1.3977E-02 | 7.4119E-03 | 6.2646E-04 | 0 |
| 8 | -3.5889 | -1.0518E-01 | -1.1659E-02 | 2.9215E-02 | -4.9359E-02 | -2.1883E-02 | 8.9444E-02 | -3.9025E-02 |
| 9 | 1.0809 | -1.5821E-01 | 7.4805E-02 | -6.8396E-03 | 2.0751E-02 | -4.0874E-03 | -2.2685E-03 | 4.5246E-04 |
| 10 | -6.1343 | -1.4314E-01 | -1.3044E-01 | 2.0364E-01 | -5.6319E-02 | -1.3066E-02 | 4.4874E-03 | 3.8363E-04 |
| 11 | -0.50872 | 2.4066E-02 | -5.2926E-02 | 2.2224E-02 | 1.0836E-02 | -2.4984E-03 | -2.5175E-03 | 6.7494E-04 |
| 12 | -28.636 | -1.645E-01 | 7.3238E-02 | -4.2013E-02 | 2.0905E-02 | -5.8668E-03 | 8.5313E-04 | -5.0919E-05 |
| 13 | -6.0609 | -5.8742E-02 | 2.5704E-02 | -9.3153E-03 | 2.3146E-03 | -3.8229E-04 | 3.5575E-05 | -1.3404E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
