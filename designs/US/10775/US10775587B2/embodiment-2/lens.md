# Miniature camera lens, 5 elements, 3.893 mm, f/1.89

- lens: US10775587B2/embodiment-2
- source: US10775587B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.893
- f_number: 1.89
- half_field_deg: 39.575
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.893 mm at
f/1.89, with a half field of 39.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.412 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.575 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.37 | 0.648 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 6.464 | 0.088 | air | asphere |
| 3 | -57.405 | 0.216 | 1.847 / 23.8 | element 2, asphere |
| 4 | 7.345 | 0.429 | air | asphere |
| 5 | -8.387 | 0.257 | 2.024 / 20.41 | element 3, asphere |
| 6 | -10.059 | 0.413 | air | asphere |
| 7 | -6.215 | 0.714 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.088 | 0.332 | air | asphere |
| 9 | -2.647 | 0.383 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.842 | 0.367 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.017332 | -7.713E-03 | 7.1476E-02 | -1.9913E-01 | 3.4605E-01 | -3.8279E-01 | 2.5472E-01 | -8.1689E-02 |
| 2 | -70.285 | 6.2353E-03 | -1.5752E-01 | 6.4614E-01 | -1.371E+00 | 1.6516E+00 | -1.0795E+00 | 2.91E-01 |
| 3 | 99.113 | -1.1265E-02 | 1.0524E-01 | -2.7918E-02 | -6.2797E-02 | 6.7355E-02 | -9.0306E-03 | -1.5999E-03 |
| 4 | 27.402 | -1.7125E-02 | 6.662E-01 | -3.1838E+00 | 9.8114E+00 | -1.7072E+01 | 1.5581E+01 | -5.7884E+00 |
| 5 | 87.193 | -1.7755E-01 | 3.3739E-01 | -1.752E+00 | 5.5378E+00 | -1.0169E+01 | 9.8685E+00 | -3.8884E+00 |
| 6 | 4.726 | -1.3716E-01 | 4.3755E-03 | 1.5725E-01 | -3.9645E-01 | 4.2907E-01 | -1.8523E-01 | 1.9478E-02 |
| 7 | 7.2986 | -7.7597E-02 | 6.8365E-02 | -7.5257E-02 | 6.1755E-02 | -2.4339E-02 | 4.3999E-03 | -3.0576E-04 |
| 8 | -0.85794 | 1.5213E-01 | -1.3681E-01 | 1.0533E-01 | -4.3231E-02 | 1.0707E-02 | -1.5355E-03 | 8.6682E-05 |
| 9 | -9.6526 | -7.3878E-02 | 2.7324E-02 | -3.2885E-03 | 2.3667E-04 | -5.6318E-05 | 9.3774E-06 | -5.0265E-07 |
| 10 | -12.741 | -6.0798E-02 | 2.3219E-02 | -7.8856E-03 | 1.7404E-03 | -2.3915E-04 | 1.8924E-05 | -6.4868E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.893 | mm | 0.0156 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.619 | mm | 0.061 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -52.99 | mm | 0.424 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.964 | mm | 0.0157 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -53.4298). The patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Aperture: the F-number is calculated from the printed entrance pupil diameter of 2.06 mm. Field:
  the text gives a full field of 79.15 degrees.
