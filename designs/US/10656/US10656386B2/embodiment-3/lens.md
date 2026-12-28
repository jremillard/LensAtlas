# Wide-angle lens, 6 elements, 3.07 mm, f/1.86

- lens: US10656386B2/embodiment-3
- source: US10656386B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 1.86
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.07 mm at f/1.86, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.784 | 0.312 | 1.545 / 56 | element 1, asphere |
| 2 | 352.016 | -0.03 | air | asphere |
| 3 | infinity | 0.223 | air | stop |
| 4 | -5.163 | 0.419 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.689 | -0.148 | air | asphere |
| 6 | infinity | 0.198 | air |  |
| 7 | 2.447 | 0.255 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.825 | 0.269 | air | asphere |
| 9 | -11.616 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 10 | 4.714 | 0.176 | air | asphere |
| 11 | 3.663 | 0.811 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.784 | 0.213 | air | asphere |
| 13 | -2.884 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.993 | 0.65 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.0264 | -6.1488E-02 | -5.3689E-02 | -2.9959E-02 | -8.9024E-02 | 1.0338E-01 | 0 | 0 |
| 2 | 90 | -9.2151E-02 | -1.1544E-01 | 2.1625E-01 | -3.0893E-01 | 2.1201E-01 | 0 | 0 |
| 4 | -62.009 | -2.0263E-02 | -4.5953E-03 | -6.112E-02 | 1.9716E-01 | -2.3824E-01 | 0 | 0 |
| 5 | -1.2672 | -2.3732E-01 | 3.4808E-01 | -4.4297E-01 | 2.0668E-01 | -6.8185E-02 | 0 | 0 |
| 7 | -31.743 | -1.6154E-01 | -4.5578E-01 | 8.35E-01 | -7.2029E-01 | 2.3571E-02 | 2.2626E-01 | 0 |
| 8 | -7.5462 | 1.2278E-05 | -3.9393E-01 | 6.8269E-01 | -5.5349E-01 | 1.9083E-01 | -2.2355E-02 | 0 |
| 9 | 18.09 | -2.367E-01 | 1.047E+00 | -2.5281E+00 | 3.6182E+00 | -2.9626E+00 | 1.2849E+00 | -2.3079E-01 |
| 10 | 2.9822 | -6.0461E-01 | 1.555E+00 | -2.8053E+00 | 3.0323E+00 | -1.9799E+00 | 7.2894E-01 | -1.1401E-01 |
| 11 | -33.705 | -3.5299E-01 | 8.2541E-01 | -1.0145E+00 | 7.382E-01 | -3.2523E-01 | 7.8258E-02 | -7.7332E-03 |
| 12 | -3.2481 | -7.0069E-02 | 2.6502E-02 | 1.0619E-01 | -9.7923E-02 | 3.6557E-02 | -6.5095E-03 | 4.5521E-04 |
| 13 | -40.116 | -7.3717E-02 | 7.0775E-02 | -1.2563E-01 | 8.6242E-02 | -2.6884E-02 | 3.9936E-03 | -2.3153E-04 |
| 14 | -7.2188 | -3.9387E-02 | -1.7549E-03 | 2.8509E-03 | -8.3115E-04 | 1.3031E-04 | -1.1605E-05 | 4.5252E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.74 | mm | 0.0779 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.32 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
