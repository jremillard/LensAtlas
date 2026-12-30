# Miniature camera lens, 5 elements, 7.15 mm

- lens: US11435554B2/embodiment-2
- source: US11435554B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.15
- f_number: not given
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 7.15 mm, with a half field of 16.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8514 | 1.2808 | 1.55 / 56.1 | element 1, asphere |
| 2 | -3.5975 | 0.0548 | air | asphere |
| 3 | -3.0857 | 0.3105 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.681 | 0.2647 | air | asphere |
| 5 | infinity | 0.2938 | air | stop in the patent, stop |
| 6 | 13.0405 | 0.2691 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -12.7363 | 0.3106 | air | 6 in the patent, asphere |
| 8 | -5.1163 | 0.26 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 20.4982 | 1.6582 | air | 8 in the patent, asphere |
| 10 | -4.9417 | 0.272 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -18.8159 | 0.6096 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.606 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3269 | 3.622E-03 | 1.3007E-02 | -2.142E-02 | 2.4524E-02 | -1.589E-02 | 5.652E-03 | -8.8E-04 |
| 2 | -53.9462 | 1.1703E-02 | 5.7752E-02 | -1.0738E-01 | 2.0698E-02 | 1.0215E-01 | -1.1597E-01 | 5.6443E-02 |
| 3 | -43.3374 | 6.142E-03 | 5.5697E-02 | -6.421E-02 | -1.1146E-01 | 3.1124E-01 | -2.9871E-01 | 1.4647E-01 |
| 4 | -53.3488 | 1.3852E-01 | -3.5074E-01 | 1.3582E+00 | -3.6324E+00 | 6.1801E+00 | -6.5944E+00 | 4.2957E+00 |
| 6 | 99 | -6.368E-02 | 3.2919E-02 | -2.1809E-01 | 2.874E-01 | -2.4158E-01 | 1.0644E-01 | -1.715E-02 |
| 7 | 12.1536 | -4.178E-02 | -2.662E-02 | -5.21E-02 | 6.2561E-02 | -2.7426E-02 | -3.26E-03 | 5.512E-03 |
| 8 | -69.6135 | -2.62E-02 | 3.7653E-02 | 4.1712E-02 | -5.383E-02 | 2.1067E-02 | -3.53E-03 | 2.17E-04 |
| 9 | 99 | 6.3994E-02 | -1.755E-02 | 1.0275E-01 | -9.994E-02 | 4.3486E-02 | -9.81E-03 | 8.93E-04 |
| 10 | 1.5282 | -1.8666E-01 | 8.186E-02 | -4.328E-02 | 1.4386E-02 | -2.0349E-03 | 7.31E-05 | 3.89E-06 |
| 11 | 132.4224 | -1.8607E-01 | 9.7703E-02 | -6.355E-02 | 3.1214E-02 | -1.0118E-02 | 1.792E-03 | -1.3E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.9617E-06 | 5.62E-06 |
| 2 | -1.3417E-02 | 1.274E-03 |
| 3 | -3.6878E-02 | 3.8E-03 |
| 4 | -1.5636E+00 | 2.4409E-01 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.15 | mm | 0.0286 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.85 | mm | 0.0228 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 9.72 | mm | 0.0778 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.47 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -12.36 | mm | 0.0989 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 7.09981),
  `f_element2` (calculated -2.8168). The patent means something else, or the number was misread.
