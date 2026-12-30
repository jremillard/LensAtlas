# Miniature camera lens, 6 elements, 4.312 mm, f/2

- lens: US10877247B2/embodiment-1
- source: US10877247B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.312
- f_number: 2
- half_field_deg: 39.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.312 mm at f/2, with a half field of
39.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.247 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.987 | 0.397 | 1.603 / 38 | element 1, asphere |
| 2 | 4.174 | 0.024 | air | asphere |
| 3 | 4.31 | 0.561 | 1.544 / 55.9 | element 2, asphere |
| 4 | 14.811 | 0.043 | air | asphere |
| 5 | 5.069 | 0.22 | 1.639 / 23.5 | element 3, asphere |
| 6 | 2.465 | 0.229 | air | asphere |
| 7 | 8.489 | 0.733 | 1.7521 / 55.8 | element 4, asphere |
| 8 | -18.689 | 0.457 | air | asphere |
| 9 | -3.402 | 0.423 | 1.65 / 21.4 | element 5, asphere |
| 10 | -11.087 | 0.059 | air | asphere |
| 11 | 1.818 | 1.102 | 1.535 / 55.7 | element 6, asphere |
| 12 | 1.492 | 0.442 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.072648 | -1.4558628E-02 | -4.578928E-03 | -1.632749E-02 | 1.2781127E-02 | -9.661019E-03 | 5.280811E-03 | -1.62E-03 |
| 2 | 8.4037 | -1.9908903E-02 | -4.8105509E-02 | 3.3158915E-02 | 4.145459E-03 | -1.2596203E-02 | 4.705656E-03 | -1.27715E-03 |
| 3 | 3.6468 | 1.8952334E-02 | -2.7611857E-02 | 1.1434732E-02 | 4.2507405E-02 | -2.5962315E-02 | -1.255937E-03 | 1.407825E-03 |
| 4 | -439.72 | -2.8156977E-02 | 1.5441366E-02 | -1.3345169E-01 | 7.124453E-02 | 1.5610237E-02 | -1.3313814E-02 | 6.33646E-04 |
| 5 | -0.93374 | -1.2932456E-01 | 4.346408E-03 | -3.9754292E-02 | -3.4326624E-02 | 8.6394375E-02 | -3.23435E-02 | 2.377272E-03 |
| 6 | -10.264 | -1.601298E-02 | 4.3764883E-02 | -1.2395516E-01 | 1.9218386E-01 | -1.3059898E-01 | 3.2972002E-02 | 1.686358E-03 |
| 7 | -66.497 | 3.86363E-03 | -1.6683589E-02 | 6.8486114E-02 | -5.7482917E-02 | -4.114463E-03 | 2.43E-02 | -9.02E-03 |
| 8 | -833.15 | 2.306936E-03 | -7.3276908E-02 | 1.2383397E-01 | -9.8937897E-02 | 4.1629276E-02 | -6.51E-03 | -1.89E-04 |
| 9 | -27.546 | 1.3425762E-01 | -2.901182E-01 | 3.9150532E-01 | -4.3925488E-01 | 3.05E-01 | -1.16E-01 | 1.78E-02 |
| 10 | -16.653 | -9.2340556E-02 | 2.0955079E-01 | -2.6338406E-01 | 1.74E-01 | -6.52E-02 | 1.27E-02 | -9.91E-04 |
| 11 | -16.626 | -9.2340556E-02 | 3.130561E-02 | -3.184298E-03 | 2.51244E-05 | 4.24399E-05 | 1.9E-06 | -1.01E-06 |
| 12 | -4.6995 | -1.3617166E-01 | 1.5469498E-02 | -2.68268E-03 | 1.87E-04 | 2.96E-06 | -6.37E-07 | -7.63E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.312 | mm | 0.0172 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.092340556), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
