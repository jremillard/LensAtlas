# Camera lens, 6 elements, 2.935 mm, f/5.81

- lens: US11586015B2/embodiment-1
- source: US11586015B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.935
- f_number: 5.81
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and electronic
device comprising same". It has 6 elements and 6 aspheric surfaces. The focal length is 2.935 mm at
f/5.81, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.65038 / 21.52 | element 1 |
| 2 | 36.518 | 0.025 | air |  |
| 3 | 1.88 | 0.72947 | 1.5441 / 56.09 | element 2, conic |
| 4 | -2.1552 | 0.02 | air | conic |
| 5 | 3.215 | 0.18 | 1.65038 / 21.52 | element 3, conic |
| 6 | 1.2091 | 0.40019 | air | asphere |
| 7 | -100 | 0.28973 | 1.65038 / 21.52 | element 4, asphere |
| 8 | -24.6181 | 0.15931 | air | asphere |
| 9 | -3.5715 | 0.545 | 1.5348 / 55.71 | element 5 |
| 10 | -0.979 | 0.24997 | air | asphere |
| 11 | 3.0434 | 0.39012 | 1.5441 / 56.09 | element 6, asphere |
| 12 | 0.8054 | 0.3262 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.49999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5201E-01 | -2.95618E-01 | 3.667546E+00 | -1.7507979E+01 | 4.9858368E+01 | -8.6887113E+01 | 9.082713E+01 |
| 2 | 0 | -8.01904E-01 | 4.040848E+00 | -1.574523E+01 | 4.5026184E+01 | -8.945631E+01 | 1.20414215E+02 | -1.04561342E+02 |
| 3 | -8.710805 | -5.88696E-01 | 4.035398E+00 | -1.5912294E+01 | 4.2808926E+01 | -7.8742584E+01 | 9.6550925E+01 | -7.5206307E+01 |
| 4 | -60.741292 | -4.34831E-01 | 6.2049E-01 | -2.16093E-01 | -2.200851E+00 | 7.013876E+00 | -1.1024323E+01 | 9.850996E+00 |
| 5 | -7.983587 | -2.12419E-01 | -1.230995E+00 | 7.0393E+00 | -1.8586252E+01 | 3.0752132E+01 | -3.305157E+01 | 2.2299761E+01 |
| 6 | -6.745827 | -3.2776E-02 | -1.90268E-01 | 8.80698E-01 | -6.00135E-01 | -2.17356E+00 | 5.808451E+00 | -6.308927E+00 |
| 7 | 225.406284 | -3.804E-02 | -1.26573E-01 | 2.59696E-01 | -3.96589E-01 | 4.72446E-01 | -2.03912E-01 | 0 |
| 8 | 92.656417 | -7.3569E-02 | -1.76189E-01 | 9.93979E-01 | -3.54489E+00 | 7.449524E+00 | -9.461351E+00 | 7.249042E+00 |
| 10 | -6.049507 | -3.78117E-01 | 1.037453E+00 | -2.328884E+00 | 3.872309E+00 | -4.199768E+00 | 2.902997E+00 | -1.241756E+00 |
| 11 | 0.401606 | -3.0981E-01 | 9.1516E-02 | 1.38452E-01 | -2.19011E-01 | 1.48161E-01 | -5.5931E-02 | 1.2165E-02 |
| 12 | -3.831134 | -2.05935E-01 | 1.69506E-01 | -9.7757E-02 | 3.7479E-02 | -9.586E-03 | 1.59E-03 | -1.61E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -5.2319427E+01 | 1.2755691E+01 |
| 2 | 5.2766692E+01 | -1.1743754E+01 |
| 3 | 3.3568708E+01 | -6.576702E+00 |
| 4 | -4.75282E+00 | 9.60809E-01 |
| 5 | -8.534529E+00 | 1.40941E+00 |
| 6 | 3.358196E+00 | -7.12967E-01 |
| 8 | -3.049947E+00 | 5.36233E-01 |
| 10 | 3.00667E-01 | -3.16E-02 |
| 11 | -1.43E-03 | 7E-05 |
| 12 | 9E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.935 | mm | 0.0117 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
