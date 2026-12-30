# Miniature camera lens, 6 elements, 4.829 mm, f/1.8

- lens: US11474328B2/embodiment-6
- source: US11474328B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.73
- f_number: 1.8
- half_field_deg: 41.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.73 mm at f/1.8, with a
half field of 41.03 degrees.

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
- Half field: 41.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.569 | air | stop |
| 2 | 1.758 | 0.92 | 1.54 / 56 | element 1, asphere |
| 3 | 9.67 | 0.03 | air | asphere |
| 4 | 12.187 | 0.252 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.958 | 0.366 | air | asphere |
| 6 | 101.061 | 0.223 | 1.66 / 20.37 | element 3, asphere |
| 7 | 27.286 | 0.236 | air | asphere |
| 8 | 9.91 | 0.43 | 1.54 / 56 | element 4, asphere |
| 9 | 6.62 | 0.369 | air | asphere |
| 10 | 13.14 | 0.518 | 1.54 / 56 | element 5, asphere |
| 11 | -2.32 | 0.837 | air | asphere |
| 12 | -1.805 | 0.369 | 1.54 / 56 | element 6, asphere |
| 13 | 11.642 | 0.308 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 |  |
| 15 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.75816 | 1.4747E-02 | 1.3843E-02 | -1.4776E-02 | 1.4633E-02 | -9.8926E-03 | 4.8288E-03 | -1.3112E-03 |
| 3 | 48.601 | -1.6029E-01 | 2.3113E-01 | -2.9248E-02 | -3.1956E-01 | 3.9259E-01 | -1.9581E-01 | 3.6508E-02 |
| 4 | 98.781 | -1.6982E-01 | 3.4928E-01 | -2.9868E-01 | 5.6396E-02 | 8.3453E-02 | -5.367E-02 | 8.9019E-03 |
| 5 | -19.635 | 7.9038E-03 | 1.2676E-01 | -1.6303E-01 | 8.4158E-02 | 2.349E-02 | -4.5616E-02 | 1.6064E-02 |
| 6 | 58.15 | -1.5E-01 | 2.7703E-01 | -8.3732E-01 | 1.4937E+00 | -1.6709E+00 | 1.0171E+00 | -2.5038E-01 |
| 7 | 86.08 | -1.8363E-01 | 3.2124E-01 | -6.5848E-01 | 8.8239E-01 | -7.5941E-01 | 3.7346E-01 | -7.3753E-02 |
| 8 | -32.119 | -1.9109E-01 | 1.2809E-01 | 1.837E-03 | -1.1913E-01 | 1.0679E-01 | -3.6728E-02 | 4.4574E-03 |
| 9 | -9.7956 | -1.6379E-01 | 4.7665E-02 | 1.7769E-02 | -3.6343E-02 | 1.7891E-02 | -3.1912E-03 | 1.4244E-04 |
| 10 | 14.299 | -3.6053E-02 | -3.386E-02 | 1.5855E-02 | -1.8183E-03 | -2.6521E-03 | 1.2276E-03 | -1.4528E-04 |
| 11 | -2.5794 | 2.1573E-02 | -2.2589E-02 | 4.2143E-03 | 1.9148E-03 | -8.3801E-04 | 1.1365E-04 | -5.3819E-06 |
| 12 | -0.66588 | 1.7486E-02 | -2.6498E-03 | 3.5924E-03 | -1.0074E-03 | 1.3965E-04 | -1.0067E-05 | 3.0889E-07 |
| 13 | -92.216 | -3.722E-02 | 1.4563E-02 | -4.5938E-03 | 8.9E-04 | -1.0658E-04 | 7.1553E-06 | -2.001E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.73 | mm | 0.112 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 4.820 mm, 1.9 % above the printed 4.73 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
