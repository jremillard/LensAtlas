# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-3
- source: US11846757B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half
field of 24.2 degrees.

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
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6137 | air | 0 in the patent, stop |
| 2 | 1.5504 | 0.9594 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -20.3115 | 0.05 | air | 2 in the patent, asphere |
| 4 | 50.0808 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.6527 | 0.3197 | air | 4 in the patent, asphere |
| 6 | 4.8327 | 0.2425 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 2.5661 | 0.4585 | air | 6 in the patent, asphere |
| 8 | 31.374 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 12.2752 | 0.0734 | air | 8 in the patent, asphere |
| 10 | -18.7314 | 0.2775 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -20 | 1.2035 | air | 10 in the patent, asphere |
| 12 | -4.2363 | 0.5955 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.2612 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3988 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0843 | -6.9E-04 | 1.092E-03 | -3.34E-03 | 3.697E-03 | -1.9E-03 | 0 | 0 |
| 3 | -55.3321 | -4.452E-02 | 1.9125E-01 | -2.2467E-01 | 1.192E-01 | -2.425E-02 | 0 | 0 |
| 4 | 99 | -7.597E-02 | 3.0284E-01 | -3.438E-01 | 1.8971E-01 | -4.101E-02 | 0 | 0 |
| 5 | 0.702 | -1.96E-02 | 2.265E-01 | -2.3564E-01 | 2.3608E-01 | -1.1041E-01 | 0 | 0 |
| 6 | 11.1018 | 3.5518E-02 | 1.0623E-01 | 7.3083E-02 | -3.429E-02 | 2.0502E-02 | 0 | 0 |
| 7 | -1.9877 | 4.2271E-02 | -4.645E-02 | 4.9789E-01 | -7.0055E-01 | 5.6414E-01 | 0 | 0 |
| 8 | 99 | -1.2636E-01 | -5.4103E-01 | 3.5651E-01 | 2.3563E-01 | -3.343E-01 | 0 | 0 |
| 9 | 60.6271 | 2.3925E-01 | -9.5874E-01 | 1.0848E+00 | -5.7816E-01 | 1.2128E-01 | 0 | 0 |
| 10 | 97.1 | 1.7629E-01 | -2.3315E-01 | 2.221E-01 | -1.0567E-01 | 1.8185E-02 | 0 | 0 |
| 11 | -99 | -7.437E-02 | 1.1135E-01 | -1.604E-02 | -1.427E-02 | 3.532E-03 | 0 | 0 |
| 12 | -63.4877 | -2.432E-01 | 2.1512E-01 | -1.8506E-01 | 1.0085E-01 | -2.945E-02 | 4.356E-03 | -2.5937E-04 |
| 13 | 99 | -1.8846E-01 | 1.3558E-01 | -9.013E-02 | 3.5636E-02 | -7.69E-03 | 7.93E-04 | -2.4734E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | -7.68 | mm | 0.0614 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.91 | mm | 0.0473 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -10.4 | mm | 0.0832 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -37.06 | mm | 0.296 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -500.81 | mm | 4.01 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.976 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
