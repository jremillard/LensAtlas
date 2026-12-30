# Miniature camera lens, 5 elements, 3.387 mm, f/2.45

- lens: US9465193B2/embodiment-2
- source: US9465193B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.387
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.387 mm at f/2.45, with a half field of
33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2801 | 0.6414 | 1.53556 | element 1, asphere |
| 2 | -5.1048 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 12.5776 | 0.3 | 1.64 / 23 | element 2, asphere |
| 5 | 1.6842 | 0.2284 | air | asphere |
| 6 | 11.0073 | 0.355 | 1.53556 | element 3, asphere |
| 7 | infinity | 0.3235 | air |  |
| 8 | -3.2415 | 0.4676 | 1.64 / 23 | element 4, asphere |
| 9 | -5.6321 | 0.055 | air | asphere |
| 10 | 1.4826 | 0.5585 | 1.53556 | element 5, asphere |
| 11 | 1.2108 | 0.1592 | air | asphere |
| 12 | infinity | 0.3 | 1.62 / 64 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.10738 | -1.9082E-02 | -9.9981E-04 | -5.8806E-02 | 1.0379E-02 | -6.5891E-02 | 0 |
| 2 | -93.209 | 1.2445E-02 | -2.1501E-02 | -4.0995E-02 | -3.3752E-01 | 4.5009E-01 | 0 |
| 4 | 92.829 | 2.5553E-02 | 1.8011E-01 | -5.0392E-01 | 6.103E-01 | -1.8093E-01 | 0 |
| 5 | -6.9459 | 1.1646E-01 | 2.5639E-01 | -4.8488E-01 | 6.4623E-01 | 1.2825E-02 | 0 |
| 6 | -1239.1 | -5.8983E-04 | -9.5556E-02 | 2.0519E-01 | -2.1892E-01 | -9.8663E-02 | 0 |
| 8 | -145.07 | -6.8535E-02 | 3.8451E-02 | -2.3296E-01 | 7.1944E-02 | 1.623E-01 | -2.0121E-01 |
| 9 | 15.765 | -2.4612E-02 | 3.7582E-03 | -3.1717E-02 | 3.1079E-02 | -1.9065E-02 | 4.7655E-03 |
| 10 | -15.766 | -2.4584E-01 | 7.2945E-02 | 1.4393E-02 | -7.9326E-03 | 2.9259E-04 | 1.354E-04 |
| 11 | -7.0197 | -1.4341E-01 | 5.7976E-02 | -2.1742E-02 | 4.0914E-03 | -2.8237E-04 | 7.9249E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.387 | mm | 0.0135 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
