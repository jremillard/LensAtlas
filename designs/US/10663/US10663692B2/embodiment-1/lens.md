# Miniature camera lens, 6 elements, 4.338 mm, f/2

- lens: US10663692B2/embodiment-1
- source: US10663692B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.338
- f_number: 2
- half_field_deg: 38.995
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.338 mm at f/2, with a half field of
38.995 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.335 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.833 | 0.421 | 1.7313 / 56.3 | element 1, asphere |
| 2 | 2.379 | 0.239 | air | asphere |
| 3 | 2.786 | 0.409 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.428 | 0.303 | air | asphere |
| 5 | -525.386 | 0.259 | 1.729 / 21 | element 3, asphere |
| 6 | -512.003 | 0.186 | air | asphere |
| 7 | -2.808 | 0.599 | 1.53 / 57.03 | element 4, asphere |
| 8 | -1.514 | 0.049 | air | asphere |
| 9 | -1.829 | 0.251 | 1.614 / 25.6 | element 5, asphere |
| 10 | -4.977 | 0.264 | air | asphere |
| 11 | 1.743 | 1 | 1.5178 / 34.89 | element 6, asphere |
| 12 | 1.657 | 0.668 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47982 | -1.2214858E-02 | 7.487557E-03 | -1.099464E-02 | 1.3388522E-02 | -9.960431E-03 | 3.143529E-03 | -2.98805E-04 |
| 2 | 0.63217 | -1.7584584E-02 | -8.85049E-04 | 7.128164E-03 | -4.11934E-04 | -1.2232396E-02 | 8.13055E-03 | -2.172135E-03 |
| 3 | -7.3755 | 2.88309E-03 | -3.8227344E-02 | 3.073677E-03 | 3.7038629E-02 | -7.1154402E-02 | 3.3143812E-02 | -3.722386E-03 |
| 4 | 12.527 | -5.5148615E-02 | -3.2134967E-02 | -3.7392016E-02 | 5.9503094E-02 | -6.7150544E-02 | 2.790265E-02 | -1.396035E-03 |
| 5 | 48448 | -7.0781336E-02 | -3.2378096E-02 | -5.9506651E-02 | -8.583994E-03 | 2.6792273E-02 | 3.304142E-03 | -2.299568E-03 |
| 6 | -350940000 | -3.6729992E-02 | 4.2248265E-02 | -1.4186402E-01 | 1.5057774E-01 | -8.7159515E-02 | 2.1362679E-02 | 3.81168E-04 |
| 7 | 3.2803 | -2.7406175E-02 | 4.4221455E-02 | 7.2888075E-02 | -5.7626593E-02 | -1.1796516E-02 | 2.0961002E-02 | -3.814838E-03 |
| 8 | -0.34677 | 2.186624E-03 | -3.8630703E-02 | 6.0188422E-02 | -3.7528373E-02 | 1.7765867E-02 | -2.909526E-03 | 3.98805E-05 |
| 9 | -6.6249 | 1.8456288E-02 | -1.9524506E-01 | 3.6225972E-01 | -4.302527E-01 | 3.0187986E-01 | -1.1181211E-01 | 1.6623823E-02 |
| 10 | -2.809 | -1.5409654E-01 | 2.3773925E-01 | -2.5676007E-01 | 1.7114116E-01 | -6.3847913E-02 | 1.23E-02 | -9.7E-04 |
| 11 | -11.63 | -1.5409654E-01 | 3.1077686E-02 | -2.095249E-03 | -2.71587E-04 | 1.18E-05 | 7.3E-06 | -6.69E-07 |
| 12 | -4.4125 | -1.0988104E-01 | 1.6399311E-02 | -2.992301E-03 | 3.20039E-04 | -1.74E-05 | 4.36E-07 | -9.63E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.338 | mm | 0.0174 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15409654), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
