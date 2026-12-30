# Miniature camera lens, 6 elements, 4.27 mm, f/2.3

- lens: US8885268B2/embodiment-6
- source: US8885268B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.3
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image collecting
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.27 mm at f/2.3, with a
half field of 33.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.307 | air | stop |
| 2 | 1.46 | 0.538 | 1.535 / 55.7 | element 1, asphere |
| 3 | 4.578 | 0.1 | air | asphere |
| 4 | 37.283 | 0.221 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.402 | 0.097 | air | asphere |
| 6 | 1.787 | 0.257 | 1.535 / 56.3 | element 3, asphere |
| 7 | 2.701 | 0.453 | air | asphere |
| 8 | -6.238 | 0.237 | 1.535 / 56.3 | element 4, asphere |
| 9 | -4.164 | 0.294 | air | asphere |
| 10 | -0.933 | 0.24 | 1.607 / 26.6 | element 5, asphere |
| 11 | -1.021 | 0.121 | air | asphere |
| 12 | 1.77 | 0.65 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.34 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15789 | 1.3312E-03 | 4.312E-03 | -3.5576E-03 | -4.7508E-02 | 9.8917E-02 | -7.7515E-02 | 0 |
| 3 | 9.8264 | -1.0176E-01 | -2.5662E-02 | 3.1236E-02 | -4.3665E-02 | 4.4267E-02 | -3.6527E-02 | 0 |
| 4 | -20 | -7.3988E-02 | 4.47E-02 | 8.2757E-02 | -1.2312E-01 | 4.7237E-02 | 1.5158E-02 | 0 |
| 5 | -44.564 | -2.0147E-03 | 7.3008E-02 | 9.1472E-02 | -2.0877E-01 | 1.5351E-01 | -2.4257E-02 | 0 |
| 6 | -9.3213 | -6.9483E-02 | -3.6331E-02 | -5.9184E-02 | 5.2136E-02 | 1.1726E-03 | -9.6459E-08 | 0 |
| 7 | -2.5265 | -8.9538E-02 | -8.0196E-02 | -1.1916E-03 | -2.3481E-03 | -2.2948E-03 | 4.8493E-04 | 0 |
| 8 | 20 | -1.8637E-01 | -1.0089E-01 | -2.7555E-02 | 2.4508E-02 | 2.1076E-02 | 6.2486E-02 | -4.8372E-02 |
| 9 | 7.0462 | -1.2337E-01 | -7.1589E-02 | 2.8393E-02 | 4.4011E-02 | 1.0005E-02 | 1.0492E-03 | 1.6203E-04 |
| 10 | -4.9192 | -5.4909E-02 | 3.0098E-02 | 7.9668E-02 | -6.4772E-02 | 1.02E-03 | 8.3706E-03 | -2.791E-03 |
| 11 | -0.90498 | 1.6486E-01 | -4.5101E-02 | 3.2699E-02 | 7.3535E-03 | -6.9035E-03 | -4.2722E-03 | 1.7052E-03 |
| 12 | -17.668 | -1.7132E-01 | 9.3346E-02 | -6.5169E-02 | 3.8534E-02 | -1.2281E-02 | 1.8962E-03 | -1.1233E-04 |
| 13 | -7.7301 | -9.6171E-02 | 3.8148E-02 | -1.5307E-02 | 4.4882E-03 | -8.8722E-04 | 1.0305E-04 | -5.2749E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
