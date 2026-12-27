# Miniature camera lens, 6 elements, 3.185 mm

- lens: US9645358B2/embodiment-5
- source: US9645358B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.185
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.185 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.019 | air | stop |
| 2 | 4.140502117 | 0.477 | 1.565 / 58 | element 1, asphere |
| 3 | -37.07742122 | 0.368 | air | asphere |
| 4 | -3.526231941 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -12.27926271 | 0.05 | air | asphere |
| 6 | 2.833534711 | 0.689 | 1.565 / 58 | element 3, asphere |
| 7 | -11.02239986 | 0.127 | air | asphere |
| 8 | -2.629913627 | 0.23 | 1.55 / 56.5 | element 4, asphere |
| 9 | 22.14585775 | 0.254 | air | asphere |
| 10 | 6.074139672 | 1.039 | 1.565 / 54.5 | element 5, asphere |
| 11 | -0.984335077 | 0.117 | air | asphere |
| 12 | 1.540881402 | 0.386 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.573756673 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -50 | 5.124251E-02 | -1.317098E-01 | 1.213466E-01 | -1.170227E-01 | 0 | 0 |
| 3 | -50 | -6.802063E-02 | -6.597912E-02 | 1.404803E-02 | -5.363092E-02 | 0 | 0 |
| 4 | -3.997909 | 6.807902E-02 | -2.152529E-01 | 1.282031E-01 | -9.171082E-02 | 0 | 0 |
| 5 | 50 | 3.100638E-02 | -2.350054E-02 | -1.516296E-02 | 6.398474E-03 | 0 | 0 |
| 6 | -24.79839 | -9.514388E-03 | 5.875033E-03 | -1.624062E-02 | 4.46225E-03 | 0 | 0 |
| 7 | 35.68605 | -2.608812E-02 | -1.21737E-03 | -3.936182E-03 | 1.142868E-03 | 0 | 0 |
| 8 | 0.005386021 | 3.087186E-02 | 9.287802E-03 | 2.339879E-03 | -1.635195E-03 | 0 | 0 |
| 9 | -23.84944 | -3.994724E-02 | 4.290316E-03 | 4.679825E-03 | -1.856306E-03 | 0 | 0 |
| 10 | -0.7502043 | 1.557469E-03 | 3.521246E-03 | -5.299723E-03 | 4.349514E-04 | 2.839541E-04 | -8.689772E-05 |
| 11 | -3.592243 | 2.66101E-02 | -2.741395E-03 | -2.49497E-03 | -1.849866E-04 | 1.774136E-04 | -1.093383E-05 |
| 12 | -21.00777 | -2.734708E-02 | -3.374011E-03 | -2.080391E-02 | 8.812945E-03 | -1.138952E-03 | 2.079785E-05 |
| 13 | -3.754841 | -2.741784E-02 | -7.715123E-03 | 3.811583E-03 | -6.858315E-04 | 5.815953E-05 | -1.923625E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.185 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.599 | mm | 0.0528 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.627 | mm | 0.061 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.246 | mm | 0.034 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.578 | mm | 0.0126 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.763 | mm | 0.0141 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -7.69007). The patent means something else, or the number was misread.
