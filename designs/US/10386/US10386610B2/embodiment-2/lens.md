# Miniature camera lens, 6 elements, 4.295 mm, f/2.2

- lens: US10386610B2/embodiment-2
- source: US10386610B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.295
- f_number: 2.2
- half_field_deg: 42.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.295 mm at f/2.2, with a half field of
42.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.835 | 0.443 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.203 | 0.047 | air | asphere |
| 3 | 4.728 | 0.245 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 2.762 | 0.425 | air | asphere |
| 5 | 9.915 | 0.662 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.563 | 0.288 | air | asphere |
| 7 | -4.423 | 0.298 | 1.902 / 25.1 | element 4, asphere |
| 8 | -10.547 | 0.288 | air | asphere |
| 9 | 2.518 | 0.578 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 231.249 | 0.964 | air | asphere |
| 11 | -1.442 | 0.249 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -38.465 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.49334 | 2.2034E-03 | -2.3821E-03 | -3.4886E-02 | -5.2799E-03 | 7.1526E-03 | 2.5247E-02 | -2.7289E-02 |
| 2 | -3.8738 | -1.4306E-01 | 1.1051E-01 | -3.1027E-02 | -3.5565E-02 | 1.2332E-02 | 1.2194E-02 | -1.8947E-02 |
| 3 | 14.251 | -1.5829E-01 | 1.7983E-01 | -4.8388E-02 | -1.5755E-02 | 8.495E-03 | 2.5046E-03 | -1.4537E-02 |
| 4 | 4.7974 | -4.4436E-02 | 8.1914E-02 | -4.3867E-02 | 1.3691E-02 | -1.8121E-02 | 5.1344E-02 | -4.5048E-02 |
| 5 | 0 | -5.2567E-02 | -1.0403E-02 | -1.3996E-02 | -2.1783E-02 | 2.2621E-02 | -2.4814E-02 | 1.5673E-02 |
| 6 | -6.571 | -6.7428E-02 | -3.182E-02 | 1.3185E-03 | 4.8252E-03 | -1.2931E-02 | 8.4288E-03 | -2.2707E-03 |
| 7 | -53.218 | -1.2816E-01 | 7.3251E-02 | -1.2471E-02 | -1.5254E-04 | 2.242E-03 | -1.3479E-03 | 2.1747E-04 |
| 8 | -39.69 | -1.2081E-01 | 5.9403E-02 | -1.7541E-03 | -2.168E-03 | -2.4841E-04 | 1.3845E-04 | -8.2073E-06 |
| 9 | -7.194 | -5.2428E-02 | 3.9895E-03 | -1.942E-03 | -1.1408E-03 | 6.9229E-04 | -1.6682E-04 | 9.9655E-06 |
| 10 | 0 | 4.1076E-02 | -3.176E-02 | 8.9671E-03 | -1.5642E-03 | 1.7655E-04 | -1.5655E-05 | 9.7638E-07 |
| 11 | -1.3612 | 2.1739E-02 | -1.5309E-02 | 5.8783E-03 | -9.8359E-04 | 9.0221E-05 | -4.2491E-06 | 4.7406E-08 |
| 12 | -400 | 5.2983E-03 | -8.1449E-03 | 2.6966E-03 | -5.0774E-04 | 5.2812E-05 | -2.6919E-06 | 5.1697E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.295 | mm | 0.0172 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 42.01 deg | 3.928 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
