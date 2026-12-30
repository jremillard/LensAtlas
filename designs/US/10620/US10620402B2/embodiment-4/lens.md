# Miniature camera lens, 7 elements, 3.677 mm, f/1.9

- lens: US10620402B2/embodiment-4
- source: US10620402B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.677
- f_number: 1.9
- half_field_deg: 37.965
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.677 mm at f/1.9, with a half field of
37.965 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.23 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.298 | 0.398 | 1.713 / 53.8 | element 1, asphere |
| 2 | 7.094 | 0.035 | air | asphere |
| 3 | 2.497 | 0.254 | 1.661 / 20.4 | element 2, asphere |
| 4 | 1.98 | 0.514 | air | asphere |
| 5 | -5.834 | 0.189 | 1.64 / 23.5 | element 3, asphere |
| 6 | -3.803 | 0.022 | air | asphere |
| 7 | -8.535 | 1.084 | 1.545 / 54.6 | element 4, asphere |
| 8 | -8.574 | 0.025 | air | asphere |
| 9 | -40.761 | 0.231 | 1.64 / 23.5 | element 5, asphere |
| 10 | 2.674 | 0.086 | air | asphere |
| 11 | 1.444 | 0.497 | 1.713 / 53.8 | element 6, asphere |
| 12 | 66.988 | 0.873 | air | asphere |
| 13 | -0.631426121 | 0.245 | 1.535 / 56.1 | element 7, asphere |
| 14 | -0.991084097 | 0.204 | air | asphere |
| 15 | infinity | 0.11 | 1.713 / 53.83 |  |
| 16 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.10862 | 1.3632E-03 | 1.2858E-01 | -5.0186E-01 | 1.2654E+00 | -1.956E+00 | 1.9199E+00 | -1.1421E+00 | 3.6496E-01 | -4.1687E-02 |
| 2 | -459.91 | -4.6786E-02 | 2.9806E-01 | -9.2062E-01 | 2.5147E+00 | -4.942E+00 | 6.4523E+00 | -5.2775E+00 | 2.4525E+00 | -4.8651E-01 |
| 3 | -33.626 | -8.996E-02 | 3.7567E-01 | -1.6259E+00 | 5.7382E+00 | -1.384E+01 | 2.1238E+01 | -2.0187E+01 | 1.0671E+01 | -2.4083E+00 |
| 4 | 1.7401 | -1.8079E-01 | 6.9637E-02 | -8.9733E-02 | 2.7784E-01 | -8.5574E-01 | 1.0994E+00 | -5.7665E-01 | -3.8534E-02 | 1.0863E-01 |
| 5 | 0 | -2.0836E-01 | -4.6879E-02 | -1.8073E-02 | 1.1062E-01 | -2.9259E-01 | 2.3534E-01 | 2.9132E-02 | -1.0801E-01 | 4.9107E-02 |
| 6 | -1.1616 | -5.2242E-02 | -2.3001E-01 | 5.1646E-01 | -1.4115E+00 | 3.2626E+00 | -4.7757E+00 | 4.1458E+00 | -1.9033E+00 | 3.5219E-01 |
| 7 | -572.4 | 6.8219E-02 | -7.2389E-02 | 3.1051E-02 | -1.519E-02 | 1.2839E-02 | -3.8048E-03 | 0 | 0 | 0 |
| 8 | 14.571 | -2.0577E-01 | 4.1069E-02 | -4.6887E-03 | 8.6484E-03 | -4.2031E-03 | 5.7558E-04 | 0 | 0 | 0 |
| 9 | 0 | -2.2447E-01 | 5.0113E-02 | 7.1921E-03 | 5.5724E-03 | -1.1696E-03 | -8.4714E-04 | 0 | 0 | 0 |
| 10 | -99.242 | -1.8024E-01 | 8.9569E-02 | -7.2257E-02 | 8.6137E-02 | -5.7205E-02 | 1.9912E-02 | -2.7997E-03 | -1.8421E-04 | 6.9098E-05 |
| 11 | -19.111 | 1.3461E-01 | -3.2636E-01 | 4.1497E-01 | -3.5556E-01 | 1.8347E-01 | -5.448E-02 | 8.1531E-03 | -4.1161E-04 | -1.6654E-06 |
| 12 | 0 | 1.9155E-02 | -7.6892E-04 | -1.5703E-02 | 6.4029E-03 | -5.707E-04 | -2.3625E-04 | 5.76E-05 | -1.5824E-06 | -3.0671E-07 |
| 13 | -2.2516 | -9.3864E-02 | 1.1612E-01 | -4.6356E-02 | 8.1729E-03 | -6.1078E-04 | 6.302E-05 | -1.1118E-05 | -1.3024E-06 | 3.2891E-07 |
| 14 | -6.6682 | -5.1782E-02 | 1.164E-01 | -7.7225E-02 | 2.6733E-02 | -5.5931E-03 | 6.9368E-04 | -4.3388E-05 | 6.3798E-07 | 2.7564E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.677 | mm | 0.0147 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
