# Miniature camera lens, 7 elements, 7.08 mm

- lens: US11747594B2/embodiment-6
- source: US11747594B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.08
- f_number: not given
- half_field_deg: 25.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.08 mm, with a half
field of 25.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5302 | air | 0 in the patent, stop |
| 2 | 1.7433 | 0.7627 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 17.2831 | 0.02 | air | 2 in the patent, asphere |
| 4 | 4.9423 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.5691 | 0.7686 | air | 4 in the patent, asphere |
| 6 | -7.0622 | 0.22 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -5.2647 | 0.1533 | air | 6 in the patent, asphere |
| 8 | -11.3641 | 0.2037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.9727 | 0.423 | air | 8 in the patent, asphere |
| 10 | 103.5561 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -10.7152 | 0.8867 | air | 10 in the patent, asphere |
| 12 | -5.9163 | 0.4013 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -4.3367 | 0.8453 | air | 12 in the patent, asphere |
| 14 | -2.3631 | 0.2654 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -13.3184 | 0.44 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.0486 | -4.5323E-04 | -2.7E-04 | 1.843E-04 | -4.4108E-05 | -4.5353E-04 |
| 3 | -30 | -3.3914E-03 | -1.71E-04 | 4.573E-05 | 1.0275E-04 | 1.6256E-04 |
| 4 | 0.6472 | 6.4604E-04 | 9.96E-04 | 2.1374E-03 | 1.6951E-03 | 3.0695E-04 |
| 5 | 2.7719 | 2.9648E-03 | 6.0077E-03 | 2.5747E-03 | 2.0294E-03 | 4.5689E-03 |
| 6 | 25 | -2.4016E-02 | 1.91E-02 | 3.4976E-03 | 1.8173E-03 | 1.8014E-05 |
| 7 | -7.1463 | 6.3044E-03 | 1.8941E-03 | -6E-04 | 8.1452E-05 | 1.1599E-03 |
| 8 | -27.1159 | 5.4439E-02 | -2.1962E-02 | 2.3662E-03 | 1.0891E-03 | -3.5463E-04 |
| 9 | -26.1594 | -3.9991E-03 | 1.1343E-03 | 4.729E-04 | 3.0047E-04 | 4.598E-04 |
| 10 | -30 | -6.0632E-02 | -1.006E-02 | -2.282E-03 | -1.0476E-03 | -7.6776E-04 |
| 11 | 25 | -7.6647E-03 | -1.73E-03 | -4.89E-04 | -8.1507E-05 | 1.2968E-06 |
| 12 | -19.1404 | 4.5008E-03 | -9.66E-05 | -4.8E-05 | -1.1152E-05 | -2.5418E-06 |
| 13 | -7.9956 | 1.2603E-02 | -7.049E-03 | 1.4325E-03 | -1.0586E-04 | -5.7539E-07 |
| 14 | -6.2194 | -1.3941E-02 | 4.913E-04 | 4.167E-04 | -3.5161E-05 | -2.3548E-07 |
| 15 | 20.784 | -1.7316E-02 | 1.7296E-03 | -1.35E-04 | 1.0863E-05 | -6.5496E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.08 | mm | 0.0283 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 23.14 | mm | 0.185 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.36 | mm | 0.0669 | printed | lens table of Embodiment 6 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 30.91 | mm | 0.247 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -7.14 | mm | 0.0571 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 17.8 | mm | 0.142 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
