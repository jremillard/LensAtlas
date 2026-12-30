# Miniature camera lens, 6 elements, 3.851 mm, f/2

- lens: US10386601B2/embodiment-2
- source: US10386601B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.851
- f_number: 2
- half_field_deg: 42.365
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.851 mm at f/2, with a half field of
42.365 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.233 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.823 | 0.372 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.281 | 0.13 | air | asphere |
| 3 | 2.828 | 0.489 | 1.514 / 56.8 | element 2, asphere |
| 4 | 9.877 | 0.303 | air | asphere |
| 5 | -182.78 | 0.248 | 1.6019 / 20 | element 3, asphere |
| 6 | -181.105 | 0.283 | air | asphere |
| 7 | -2.75 | 0.442 | 2.128123 / 59.21 | element 4, asphere |
| 8 | -1.726 | 0.049 | air | asphere |
| 9 | -1.337 | 0.253 | 1.614 / 25.6 | element 5, asphere |
| 10 | -4.769 | 0.276 | air | asphere |
| 11 | 1.86 | 0.664 | 2.097087 / 45.96 | element 6, asphere |
| 12 | 1.943183 | 0.856 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.832 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.41347 | -1.6841126E-02 | 9.60961E-05 | -1.6042327E-02 | 1.3397526E-02 | -9.497203E-03 | 2.412159E-03 | -2.01E-03 |
| 2 | 0.39516 | -2.5939561E-02 | -7.457301E-03 | -7.816363E-03 | -7.614095E-03 | -1.2872668E-02 | 7.580946E-03 | -4.418155E-03 |
| 3 | -9.459 | 2.5032831E-02 | -4.050077E-02 | -6.891237E-03 | 3.4979167E-02 | -7.3825378E-02 | 2.6083334E-02 | -3.447511E-03 |
| 4 | 14.094 | -4.9540561E-02 | -2.8660158E-02 | -4.2255928E-02 | 5.2685402E-02 | -7.062186E-02 | 2.8510778E-02 | 7.22E-05 |
| 5 | -29564000 | -9.0737102E-02 | -5.7543365E-02 | -6.9865312E-02 | -9.879505E-03 | 3.0698881E-02 | 6.020615E-03 | -1.462454E-03 |
| 6 | -4700500 | -5.6816425E-02 | 3.4843644E-02 | -1.4190905E-01 | 1.5303052E-01 | -8.5228458E-02 | 2.0806396E-02 | -7.47606E-04 |
| 7 | 2.9693 | -5.3995049E-02 | 3.3280304E-02 | 8.0607396E-02 | -5.2211236E-02 | -1.1156695E-02 | 1.9739336E-02 | -4.47E-03 |
| 8 | -0.23263 | 1.12507E-04 | -3.6976223E-02 | 6.0158311E-02 | -3.8209945E-02 | 1.7332591E-02 | -2.805499E-03 | 1.26E-04 |
| 9 | -6.121 | 6.050339E-02 | -2.0692314E-01 | 3.5557283E-01 | -4.2925139E-01 | 3.0413033E-01 | -1.11E-01 | 1.6009073E-02 |
| 10 | -12.497 | -1.4456797E-01 | 2.3971129E-01 | -2.5598814E-01 | 1.7064027E-01 | -6.3953572E-02 | 1.2363335E-02 | -9.7E-04 |
| 11 | -11.401 | -1.4456797E-01 | 2.8331241E-02 | -1.962014E-03 | -2.52612E-04 | 1.37428E-05 | 7.2579E-06 | -7.19E-07 |
| 12 | -10.782 | -1.0339561E-01 | 1.7223227E-02 | -3.005228E-03 | 3.28E-04 | -1.81E-05 | 3.29E-07 | -5.56E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.851 | mm | 0.0154 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 42.365 deg | 3.512 | mm | 0.105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
