# Miniature camera lens, 4 elements, 4.39 mm, f/2.45

- lens: US8817386B2/embodiment-6
- source: US8817386B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.45
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 4.39 mm at f/2.45, with a half field
of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.267 | air | stop |
| 2 | 1.49284 | 0.945 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.848 | 0.036 | air | asphere |
| 4 | -19.5546 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.70359 | 0.234 | air | asphere |
| 6 | infinity | 0.29 | air |  |
| 7 | -2.72907 | 0.512 | 1.634 / 23.8 | element 3, asphere |
| 8 | -2.85896 | 0.652 | air | asphere |
| 9 | 1.66599 | 0.492 | 1.544 / 55.9 | element 4, asphere |
| 10 | 1.32334 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.516 / 64.1 |  |
| 12 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.799511 | 1.62192E-02 | 6.42237E-02 | -2.42847E-01 | 6.0673E-01 | -9.481E-01 | 7.80038E-01 | -2.63751E-01 |
| 3 | 16.4966 | 1.59855E-02 | -2.37619E-02 | -8.0452E-02 | 2.87713E-01 | -9.43926E-01 | 1.14564E+00 | -4.57426E-01 |
| 4 | 99 | 3.96919E-02 | 4.74766E-03 | -7.69725E-02 | 4.44193E-01 | -1.54938E+00 | 1.92714E+00 | -7.84276E-01 |
| 5 | -22.2211 | 1.87692E-01 | -5.28384E-02 | -1.13127E-01 | 8.49552E-01 | -1.63419E+00 | 1.37236E+00 | -3.30834E-01 |
| 7 | 5.40844 | -1.71124E-01 | 3.63219E-01 | -1.13086E+00 | 2.20727E+00 | -2.34596E+00 | 1.4215E+00 | -4.06369E-01 |
| 8 | -32.8983 | -3.7168E-01 | 4.0469E-01 | -3.55816E-01 | 1.51518E-01 | 4.66882E-02 | -5.00681E-02 | 7.70892E-03 |
| 9 | -6.4367 | -2.50431E-01 | 7.46975E-02 | -7.22014E-03 | 2.16555E-04 | -1.03981E-05 | -1.80065E-05 | 3.54094E-06 |
| 10 | -4.56232 | -1.79316E-01 | 7.36183E-02 | -2.38154E-02 | 4.22522E-03 | -9.61302E-05 | -9.88147E-05 | 1.20098E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
