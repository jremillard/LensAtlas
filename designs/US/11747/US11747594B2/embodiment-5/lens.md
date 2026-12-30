# Miniature camera lens, 7 elements, 7.19 mm

- lens: US11747594B2/embodiment-5
- source: US11747594B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.19
- f_number: not given
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.19 mm, with a half
field of 24.6 degrees.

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
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5704 | air | 0 in the patent, stop |
| 2 | 1.6066 | 0.8471 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -40.9322 | 0.02 | air | 2 in the patent, asphere |
| 4 | 11.2325 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.584 | 0.4226 | air | 4 in the patent, asphere |
| 6 | 7.594 | 0.2654 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | 10.5782 | 0.6728 | air | 6 in the patent, asphere |
| 8 | -2.8334 | 0.2 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -4.6414 | 0.6132 | air | 8 in the patent, asphere |
| 10 | -6.3444 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -31.5755 | 0.5106 | air | 10 in the patent, asphere |
| 12 | -10.9916 | 0.3387 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -8.099 | 0.3875 | air | 12 in the patent, asphere |
| 14 | -2.5762 | 0.5871 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -10.1669 | 0.295 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.3 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.0513 | -5.4174e-05 | -0.002059 | 0.0007498 | 6.5877e-05 | -0.0013847 |  |
| 3 | -30 | 0.0034421 | -0.000676 | -0.0005 | 0.00025007 | 0.00030584 | -9.3768e-05 |
| 4 | 25 | 0.001694 | 0.0049319 | 0.0041844 | 0.0017673 | 4.0174e-05 |  |
| 5 | 4.0428 | 0.0053185 | 0.010915 | 0.0065794 | 0.0061565 | 0.0062311 |  |
| 6 | 24.1223 | -0.0027401 | 0.0054339 | 0.0034509 | 0.0047565 | 0.0073063 |  |
| 7 | -30 | -0.023215 | -0.012576 | -0.002242 | 0.00056881 | 0.0017216 |  |
| 8 | 6.1382 | 0.017642 | -0.038522 | 0.0061014 | 0.0094772 | -0.019214 |  |
| 9 | -22.4062 | 0.024104 | 0.0075953 | 0.0016126 | -0.00015292 | -0.00084603 |  |
| 10 | -16.0341 | -0.029735 | 0.0023258 | 0.0005171 | 5.4632e-05 | -8.9734e-06 |  |
| 11 | 25 | -0.010265 | -0.002758 | 0.0002982 | 8.9328e-06 | -3.5188e-05 |  |
| 12 | -9.1254 | 0.0037115 | -0.000125 | -9.99e-05 | 4.5423e-05 | -6.2004e-06 |  |
| 13 | 6.6903 | 0.011612 | -0.005537 | 0.0014058 | -0.00012717 | 2.6762e-06 |  |
| 14 | -10.2895 | -0.0096305 | 0.0004424 | 0.0003537 | -3.5823e-05 | 4.3486e-07 |  |
| 15 | 11.0285 | -0.014433 | 0.0004143 | 4.353e-05 | -9.4622e-06 | 1.3843e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.19 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 46.07 | mm | 0.369 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element7 | focal length of element 7 in air |  | -6.61 | mm | 0.0529 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 40.73 | mm | 0.326 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -13.87 | mm | 0.111 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -14.58 | mm | 0.117 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 7.047 mm and the patent prints 7.19. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
