# Miniature camera lens, 6 elements, 4.09 mm, f/2.3

- lens: US8885268B2/embodiment-5
- source: US8885268B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.3
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image collecting
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.09 mm at f/2.3, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.269 | air | stop |
| 2 | 1.495 | 0.508 | 1.535 / 56.3 | element 1, asphere |
| 3 | 6.518 | 0.111 | air | asphere |
| 4 | -24.155 | 0.218 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.385 | 0.184 | air | asphere |
| 6 | 2.482 | 0.221 | 1.535 / 56.3 | element 3, asphere |
| 7 | 2.525 | 0.29 | air | asphere |
| 8 | -27.74 | 0.237 | 1.535 / 56.3 | element 4, asphere |
| 9 | -3.781 | 0.407 | air | asphere |
| 10 | -0.902 | 0.292 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.89 | 0.102 | air | asphere |
| 12 | 2.042 | 0.643 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.183 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17906 | -1.6107E-03 | 1.2898E-02 | -6.8245E-03 | -5.5725E-02 | 9.8453E-02 | -7.7512E-02 | 0 |
| 3 | 11.516 | -1.1002E-01 | 3.1506E-02 | -6.3145E-04 | -3.4953E-02 | 4.5924E-02 | -3.6527E-02 | 0 |
| 4 | 12.496 | -7.7901E-02 | 7.0273E-02 | 9.0482E-02 | -1.2454E-01 | 4.8588E-02 | 1.5158E-02 | 0 |
| 5 | -32.387 | -2.5621E-03 | 4.8551E-02 | 1.2362E-01 | -2.199E-01 | 1.5433E-01 | -2.4257E-02 | 0 |
| 6 | -13.84 | -1.1122E-01 | -6.9195E-02 | -7.8763E-02 | 4.9405E-02 | -1.9139E-03 | -1.0945E-07 | 0 |
| 7 | -10.39 | -1.0872E-01 | -7.94E-02 | -7.1256E-03 | -1.5724E-02 | -1.6707E-03 | -1.0952E-07 | 0 |
| 8 | -40 | -1.5695E-01 | -1.0828E-01 | 2.9347E-03 | 1.8161E-02 | 2.1053E-02 | 6.1853E-02 | -4.847E-02 |
| 9 | 7.2066 | -7.9263E-02 | -8.3996E-02 | 2.0451E-02 | 4.6808E-02 | 1.4203E-02 | 8.6631E-04 | -2.1257E-05 |
| 10 | -3.7935 | -4.4192E-02 | 3.0363E-02 | 7.6033E-02 | -6.5663E-02 | 1.0774E-03 | 8.7913E-03 | -2.7561E-03 |
| 11 | -0.98665 | 1.7656E-01 | -4.7737E-02 | 3.2499E-02 | 8.1716E-03 | -6.6387E-03 | -4.2885E-03 | 1.6548E-03 |
| 12 | -19.388 | -1.675E-01 | 9.2584E-02 | -6.5262E-02 | 3.8591E-02 | -1.2265E-02 | 1.8974E-03 | -1.1377E-04 |
| 13 | -7.0245 | -9.1811E-02 | 3.7813E-02 | -1.5147E-02 | 4.4874E-03 | -8.8932E-04 | 1.0321E-04 | -5.1907E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
