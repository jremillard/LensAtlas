# Miniature camera lens, 6 elements, 4.083 mm, f/2.1

- lens: US10345558B2/embodiment-4
- source: US10345558B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.083
- f_number: 2.1
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.083 mm at f/2.1, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.272 | air | stop |
| 2 | 1.832 | 0.565 | 1.535 / 55.7 | element 1, asphere |
| 3 | -16.041 | 0.04 | air | asphere |
| 4 | 2.638 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.432 | 0.337 | air | asphere |
| 6 | -8.173 | 0.35 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.265 | 0.176 | air | asphere |
| 8 | -1.904 | 0.25 | 1.535 / 55.7 | element 4, asphere |
| 9 | -4.92 | 0.221 | air | asphere |
| 10 | -1.823 | 0.302 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.888 | 0.1 | air | asphere |
| 12 | 2.044 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.297 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.068 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.083272 | 1.0302E-02 | 2.6078E-02 | -3.1775E-02 | -1.2264E-02 | 8.965E-02 | -5.6906E-02 | 0 |
| 3 | 0 | -1.2172E-02 | 1.5369E-01 | -1.566E-01 | 2.5412E-02 | 4.9854E-02 | -5.0571E-02 | 0 |
| 4 | -29.769 | -6.4239E-02 | 6.8919E-02 | 4.1798E-02 | -1.699E-01 | 4.7504E-02 | -1.1305E-02 | 0 |
| 5 | -6.0871 | -3.9581E-02 | -4.7275E-03 | 1.5731E-01 | -2.9826E-01 | 1.7382E-01 | -3.395E-02 | 0 |
| 6 | 0 | -2.9812E-02 | -5.3846E-02 | 8.8898E-03 | 6.8404E-02 | -1.4897E-03 | -1.0423E-02 | 0 |
| 7 | -9.6009 | -2.3842E-02 | -6.1248E-02 | 2.3939E-02 | 9.82E-03 | 3.1231E-02 | 7.8761E-03 | 0 |
| 8 | 0 | -2.1116E-02 | -9.2821E-02 | 9.2083E-02 | -2.6503E-02 | 3.5576E-02 | 6.4177E-02 | -4.8024E-02 |
| 9 | 15.655 | -1.9177E-01 | 2.8238E-02 | 3.712E-02 | 3.1748E-02 | -1.0321E-02 | 1.1771E-03 | 1.913E-03 |
| 10 | -12.792 | -5.369E-02 | -4.5205E-02 | 1.0349E-01 | -4.3923E-02 | 1.7031E-04 | 4.3734E-03 | -2.5662E-03 |
| 11 | -0.35088 | 8.276E-02 | -4.3724E-02 | 2.8658E-02 | 9.2025E-03 | -4.7598E-03 | -3.6939E-03 | 1.3153E-03 |
| 12 | -2.5439 | -1.8001E-01 | 9.1204E-02 | -6.5526E-02 | 3.862E-02 | -1.2211E-02 | 1.9056E-03 | -1.17E-04 |
| 13 | -1.683 | -9.8264E-02 | 3.1293E-02 | -1.3448E-02 | 4.4373E-03 | -9.111E-04 | 1.0174E-04 | -4.6157E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.0826 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
