# Miniature camera lens, 6 elements, 4.81 mm, f/2

- lens: US9664881B2/embodiment-1
- source: US9664881B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.81 mm at f/2, with a half field of 37.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.54 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.554 | 0.71 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 4.842 | 0.11 | air | asphere |
| 3 | 3.004 | 0.25 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 2.463 | 0.71 | air | asphere |
| 5 | -39.275 | 0.37 | 1.54358 / 55.7 | element 3, asphere |
| 6 | -148.87 | 0.31 | air | asphere |
| 7 | 9.155 | 0.39 | 1.54358 / 55.7 | element 4, asphere |
| 8 | -93 | 0.35 | air | asphere |
| 9 | 16.313 | 0.48 | 1.63548 / 23.9 | element 5, asphere |
| 10 | 32 | 0.11 | air | asphere |
| 11 | 2.426 | 0.38 | 1.53484 / 55.7 | element 6, asphere |
| 12 | 1.27 | 0.48 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.95 | 3.21183E-02 | 3.14673E-03 | 1.01081E-02 | -9.49564E-03 | 3.60053E-03 | 0 |
| 2 | 0 | -4.97186E-02 | 3.68929E-02 | -2.60349E-02 | 1.29673E-02 | -1.56224E-03 | 0 |
| 3 | -2.18 | -1.73013E-02 | 1.67916E-02 | 1.2231E-02 | -6.35664E-03 | 4.07778E-03 | 0 |
| 4 | 1.74 | 4.34455E-04 | 1.78154E-03 | 8.22195E-02 | -9.88721E-02 | 6.61199E-02 | 0 |
| 5 | 0 | -7.18691E-02 | 2.70321E-02 | -2.57057E-02 | 1.54301E-02 | -1.32877E-03 | 0 |
| 6 | 0 | -9.44274E-02 | 1.05783E-02 | -1.61976E-02 | 1.58215E-02 | -2.92432E-03 | 0 |
| 7 | -54.58 | -1.37922E-02 | -2.08053E-02 | -1.3767E-02 | 8.94326E-03 | -1.43645E-03 | 0 |
| 8 | -3.74 | -2.24748E-02 | -1.37069E-02 | 8.68116E-03 | -2.02814E-03 | 1.55381E-04 | 0 |
| 9 | -19.84 | -4.28128E-02 | -1.14183E-01 | 8.66318E-02 | -2.6339E-02 | 3.77907E-03 | -2.10977E-04 |
| 10 | -47.82 | -5.25457E-02 | -3.67961E-02 | 2.13394E-02 | -4.2358E-03 | 3.78772E-04 | -1.27844E-05 |
| 11 | -78.71 | -1.56116E-01 | 4.78496E-02 | -6.53124E-03 | 4.39418E-04 | -1.21226E-05 | 1.84368E-08 |
| 12 | -10.98 | -6.31606E-02 | 1.65466E-02 | -2.47654E-03 | 1.61447E-04 | -1.46987E-06 | -1.78947E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
