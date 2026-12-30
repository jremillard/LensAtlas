# Miniature camera lens, 6 elements, 4.346 mm, f/2.2

- lens: US10353180B2/embodiment-2
- source: US10353180B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.346
- f_number: 2.2
- half_field_deg: 41.665
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.346 mm at f/2.2, with a half field of
41.665 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.072 | 0.517 | 1.713 / 53.87 | element 1, asphere |
| 2 | 7.919 | 0.051 | air | asphere |
| 3 | 5.715 | 0.262 | 1.902 / 25.1 | element 2, asphere |
| 4 | 2.977 | 0.406 | air | asphere |
| 5 | 50.769 | 0.526 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.527 | 0.235 | air | asphere |
| 7 | -4.232 | 0.415 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -12.716 | 0.385 | air | asphere |
| 9 | 2.717 | 0.562 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -30.644 | 0.892 | air | asphere |
| 11 | -1.383 | 0.25 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -13.048 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.57847 | 2.6987E-03 | -1.3069E-02 | -1.9883E-02 | 4.4578E-03 | -2.2494E-03 | 1.1772E-02 | -1.0663E-02 |
| 2 | 18.669 | -1.3929E-01 | 1.0567E-01 | -2.0397E-02 | -2.9161E-02 | -5.8764E-04 | -5.3184E-03 | 5.51E-03 |
| 3 | 24.41 | -1.3976E-01 | 1.9283E-01 | -5.9669E-02 | -3.379E-02 | 4.0706E-03 | 1.1422E-02 | -8.9489E-03 |
| 4 | 5.2438 | -3.7091E-02 | 7.8438E-02 | -3.2484E-02 | 1.3589E-02 | -3.2949E-02 | 4.1205E-02 | -2.6991E-02 |
| 5 | 0 | -6.3687E-02 | -2.5134E-02 | -1.5709E-02 | -1.7731E-02 | 2.5837E-02 | -2.425E-02 | 1.7167E-02 |
| 6 | 0.61898 | -6.7853E-02 | -2.8429E-02 | -3.2868E-03 | 4.353E-03 | -1.0856E-02 | 9.8162E-03 | -3.1482E-03 |
| 7 | -39.136 | -1.2562E-01 | 7.7047E-02 | -1.0289E-02 | -4.2168E-04 | 1.6017E-03 | -1.613E-03 | 2.8062E-04 |
| 8 | -41.98 | -1.1642E-01 | 6.0733E-02 | -1.1305E-03 | -2.2065E-03 | -3.6561E-04 | 1.038E-04 | 6.0181E-06 |
| 9 | -1.6941 | -5.483E-02 | 2.4479E-03 | -4.3614E-04 | -9.2087E-04 | 6.0126E-04 | -1.9266E-04 | 2.0535E-05 |
| 10 | -75.005 | 4.6333E-02 | -3.2254E-02 | 8.8596E-03 | -1.5689E-03 | 1.7763E-04 | -1.5575E-05 | 9.09E-07 |
| 11 | -1.6423 | 2.1951E-02 | -1.567E-02 | 5.8252E-03 | -9.8881E-04 | 8.9848E-05 | -4.2257E-06 | 7.6128E-08 |
| 12 | -46.681 | 5.6219E-03 | -8.2229E-03 | 2.6625E-03 | -5.1113E-04 | 5.2673E-05 | -2.6746E-06 | 5.6282E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.346 | mm | 0.0174 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 41.665 deg | 3.928 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
