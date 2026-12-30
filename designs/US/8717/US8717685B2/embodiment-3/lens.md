# Miniature camera lens, 6 elements, 3.61 mm, f/2.2

- lens: US8717685B2/embodiment-3
- source: US8717685B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.2
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.61 mm at f/2.2, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.181 | air | stop |
| 2 | 1.798 | 0.397 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.816 | 0.112 | air | asphere |
| 4 | 1.88 | 0.26 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.73 | 0.188 | air | asphere |
| 6 | 10.376 | 0.515 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.223 | 0.188 | air | asphere |
| 8 | -0.904 | 0.446 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.168 | 0.05 | air | asphere |
| 10 | 1.248 | 0.26 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.842 | 0.756 | air | asphere |
| 12 | 2.713 | 0.415 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.443 | 0.492 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.61615 | -5.5162E-04 | 7.4296E-02 | -2.0535E-01 | 3.0192E-01 | -2.0689E-01 | 0 | 0 |
| 3 | -30 | -1.4878E-01 | 3.0871E-01 | -4.8054E-01 | 4.0417E-01 | -2.6017E-01 | 0 | 0 |
| 4 | -12.929 | -2.0174E-01 | 1.0398E-01 | -4.1525E-02 | -3.7385E-02 | -1.6619E-01 | 0 | 0 |
| 5 | -7.7454 | -1.5716E-01 | -7.1918E-02 | 1.1937E-01 | -1.5043E-01 | -2.4468E-01 | 2.1886E-01 | 0 |
| 6 | -27.826 | -1.0808E-01 | -1.5425E-01 | 1.3556E-01 | -1.8761E-01 | -6.7316E-02 | 1.5329E-01 | 0 |
| 7 | -22.012 | -2.706E-01 | -3.0028E-02 | 2.1874E-02 | 1.0773E-01 | -1.2042E-01 | 5.2549E-02 | 0 |
| 8 | -4.7789 | -2.77E-01 | -1.5822E-01 | 6.9041E-01 | -6.9497E-01 | 3.1684E-01 | -4.4129E-02 | 0 |
| 9 | 0.15397 | -1.3001E-01 | 5.3624E-02 | 1.8032E-01 | -2.1572E-01 | 9.9644E-02 | -1.2395E-02 | 0 |
| 10 | -6.6643 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | -1.4252 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -23.396 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.6647 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
