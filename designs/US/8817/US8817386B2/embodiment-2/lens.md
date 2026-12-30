# Miniature camera lens, 4 elements, 3.89 mm, f/2.88

- lens: US8817386B2/embodiment-2
- source: US8817386B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.88
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.89 mm at f/2.88, with a half field
of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2297 | 0.475 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.0527 | -0.015 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -6.0211 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.1259 | 0.551 | air | asphere |
| 6 | -1.05518 | 0.466 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.95226 | 0.746 | air | asphere |
| 8 | -50 | 0.459 | 1.535 / 56.3 | element 4, asphere |
| 9 | 2.75945 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.75531 | 2.86999E-01 | -2.09559E-01 | -1.02756E-01 | 2.91208E-01 | -3.65249E-01 | -3.58769E-01 | -1.93176E-02 |
| 2 | -3.38086 | 2.58237E-02 | 2.76148E-02 | -7.70579E-01 | 1.85622E+00 | -3.55843E+00 | 2.8306E+00 | -8.29679E-11 |
| 4 | 0 | 2.82066E-01 | -1.82247E-01 | 6.44662E-01 | -2.8187E+00 | 5.95133E+00 | -4.36921E+00 | -7.14968E-04 |
| 5 | -1.26567 | 3.20241E-01 | -5.32853E-02 | 4.07223E-01 | -4.229E-01 | 1.25216E+00 | -8.57245E-01 | 1.23973E-04 |
| 6 | -0.54073 | -1.0521E-01 | -2.70875E-01 | 6.7755E-01 | 3.61915E-02 | -3.15268E-01 | 5.69963E-01 | -2.18216E-05 |
| 7 | -0.812267 | -3.38847E-02 | 5.30081E-02 | -3.2994E-01 | 7.39584E-01 | -3.03156E-01 | -5.07904E-02 | 7.98698E-03 |
| 8 | 1 | -1.1614E-01 | 3.44746E-02 | 7.81587E-03 | -6.06219E-03 | 1.20889E-03 | -8.33143E-05 | 0 |
| 9 | -1.07047 | -1.68038E-01 | 6.99714E-02 | -2.57409E-02 | 6.43936E-03 | -9.03767E-04 | 5.31794E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The A16 row of the patent has six numbers for eight surfaces. They were given to the first six.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
