# Miniature camera lens, 7 elements, 7.07 mm

- lens: US11747594B2/embodiment-5
- source: US11747594B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.07
- f_number: not given
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.07 mm, with a half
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
| 2 | -0.0513 | -5.4174E-05 | -2.059E-03 | 7.498E-04 | 6.5877E-05 | -1.3847E-03 | 0 |
| 3 | -30 | 3.4421E-03 | -6.76E-04 | -5E-04 | 2.5007E-04 | 3.0584E-04 | -9.3768E-05 |
| 4 | 25 | 1.694E-03 | 4.9319E-03 | 4.1844E-03 | 1.7673E-03 | 4.0174E-05 | 0 |
| 5 | 4.0428 | 5.3185E-03 | 1.0915E-02 | 6.5794E-03 | 6.1565E-03 | 6.2311E-03 | 0 |
| 6 | 24.1223 | -2.7401E-03 | 5.4339E-03 | 3.4509E-03 | 4.7565E-03 | 7.3063E-03 | 0 |
| 7 | -30 | -2.3215E-02 | -1.2576E-02 | -2.242E-03 | 5.6881E-04 | 1.7216E-03 | 0 |
| 8 | 6.1382 | 1.7642E-02 | -3.8522E-02 | 6.1014E-03 | 9.4772E-03 | -1.9214E-02 | 0 |
| 9 | -22.4062 | 2.4104E-02 | 7.5953E-03 | 1.6126E-03 | -1.5292E-04 | -8.4603E-04 | 0 |
| 10 | -16.0341 | -2.9735E-02 | 2.3258E-03 | 5.171E-04 | 5.4632E-05 | -8.9734E-06 | 0 |
| 11 | 25 | -1.0265E-02 | -2.758E-03 | 2.982E-04 | 8.9328E-06 | -3.5188E-05 | 0 |
| 12 | -9.1254 | 3.7115E-03 | -1.25E-04 | -9.99E-05 | 4.5423E-05 | -6.2004E-06 | 0 |
| 13 | 6.6903 | 1.1612E-02 | -5.537E-03 | 1.4058E-03 | -1.2717E-04 | 2.6762E-06 | 0 |
| 14 | -10.2895 | -9.6305E-03 | 4.424E-04 | 3.537E-04 | -3.5823E-05 | 4.3486E-07 | 0 |
| 15 | 11.0285 | -1.4433E-02 | 4.143E-04 | 4.353E-05 | -9.4622E-06 | 1.3843E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.07 | mm | 0.0283 | printed | lens table of Embodiment 5 in text.md |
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
