# Miniature camera lens, 6 elements, 4.301 mm, f/2

- lens: US10816766B2/embodiment-2
- source: US10816766B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.301
- f_number: 2
- half_field_deg: 39.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.301 mm at f/2, with a half field of
39.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.296 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.944 | 0.747 | 1.7095 / 56.3 | element 1, asphere |
| 2 | 2.83 | 0.178 | air | asphere |
| 3 | 4.116 | 0.383 | 1.514 / 56.8 | element 2, asphere |
| 4 | 10.68 | 0.169 | air | asphere |
| 5 | -1524.077 | 0.216 | 1.8221 / 20 | element 3, asphere |
| 6 | -1524.154 | 0.25 | air | asphere |
| 7 | -2.881 | 0.54 | 1.53 / 70 | element 4, asphere |
| 8 | -1.468 | 0.082 | air | asphere |
| 9 | -1.74 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -6.59 | 0.23 | air | asphere |
| 11 | 2.119 | 1.312 | 1.5524 / 39.2 | element 6, asphere |
| 12 | 2.02383 | 0.487 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.467 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.48424 | -9.724697E-03 | 6.43229E-03 | -1.4337536E-02 | 1.3142226E-02 | -9.123083E-03 | 3.418332E-03 | -8.02181E-04 |
| 2 | 1.0752 | -5.961071E-03 | -1.0891846E-02 | 1.214623E-03 | -2.515973E-03 | -1.3001004E-02 | 7.25798E-03 | -3.406199E-03 |
| 3 | -21.616 | 1.3519457E-02 | -3.4892051E-02 | 1.581024E-03 | 3.5138193E-02 | -7.384995E-02 | 3.1997782E-02 | -3.308671E-03 |
| 4 | -0.45323 | -5.8038389E-02 | -2.9720544E-02 | -3.5003017E-02 | 5.9952828E-02 | -6.6779128E-02 | 2.8584481E-02 | -5.03638E-04 |
| 5 | 0 | -6.7501665E-02 | -3.4645078E-02 | -5.2356151E-02 | -2.814502E-03 | 2.8293174E-02 | 2.63992E-03 | -3.240837E-03 |
| 6 | 0 | -3.3093803E-02 | 4.4132362E-02 | -1.4409767E-01 | 1.5167164E-01 | -8.627673E-02 | 2.2271829E-02 | 1.044715E-03 |
| 7 | 3.9609 | -4.8171686E-02 | 4.3561288E-02 | 7.1166731E-02 | -5.7867191E-02 | -1.1201432E-02 | 2.1965291E-02 | -3.309662E-03 |
| 8 | -0.34624 | 1.6867292E-02 | -3.7120467E-02 | 6.0950025E-02 | -3.7172093E-02 | 1.782299E-02 | -3.081811E-03 | -5.07273E-05 |
| 9 | -6.9033 | 1.7455814E-02 | -1.9850846E-01 | 3.630793E-01 | -4.3029673E-01 | 3.0189129E-01 | -1.1178126E-01 | 1.6614828E-02 |
| 10 | 6.2688 | -1.7269288E-01 | 2.3819092E-01 | -2.5728957E-01 | 1.7134048E-01 | -6.3731484E-02 | 1.24E-02 | -9.86E-04 |
| 11 | -21.042 | -1.7269288E-01 | 3.1742281E-02 | -2.217256E-03 | -2.81071E-04 | 1.27E-05 | 7.61E-06 | -6.87E-07 |
| 12 | -4.1628 | -1.0864802E-01 | 1.6229825E-02 | -3.019411E-03 | 3.16908E-04 | -1.73E-05 | 4.44E-07 | -5.89E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.301 | mm | 0.0172 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.17269288), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
