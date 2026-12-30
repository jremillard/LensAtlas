# Miniature camera lens, 5 elements, 3.069 mm, f/2.04

- lens: US11378776B2/embodiment-1
- source: US11378776B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.069
- f_number: 2.04
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.069 mm at f/2.04, with a half field of
39.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.042 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.368 | 0.516 | 1.5438 / 56.03 | element 1, asphere |
| 2 | 18.672 | 0.066 | air | asphere |
| 3 | 86.37 | 0.222 | 1.661 / 20.53 | element 2, asphere |
| 4 | 3.238 | 0.216 | air | asphere |
| 5 | 5.768 | 0.433 | 1.5438 / 56.03 | element 3, asphere |
| 6 | 8.972 | 0.286 | air | asphere |
| 7 | -4.852 | 0.534 | 1.5346 / 55.69 | element 4, asphere |
| 8 | -1.161 | 0.295 | air |  |
| 9 | 1.959 | 0.332 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.733 | 0.382 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.17586 | -3.1117E-02 | 8.9672E-01 | -9.6753E+00 | 5.3995E+01 | -1.7572E+02 | 3.408E+02 | -3.8436E+02 | 2.2738E+02 | -5.2546E+01 |
| 2 | 38.516 | -1.7897E-01 | 7.9642E-01 | -5.1654E+00 | 2.4786E+01 | -8.1338E+01 | 1.5554E+02 | -1.5416E+02 | 5.7276E+01 | 5.2691E+00 |
| 3 | 93.598 | -2.1693E-01 | 8.1005E-01 | -2.7412E-02 | -9.122E+00 | 2.9518E+01 | -4.9135E+01 | 5.9893E+01 | -5.6334E+01 | 2.7019E+01 |
| 4 | 11.167 | -2.0887E-01 | 9.3117E-01 | -3.2792E+00 | 1.6564E+01 | -7.7916E+01 | 2.2423E+02 | -3.6595E+02 | 3.1621E+02 | -1.1188E+02 |
| 5 | -12.762 | -3.6379E-01 | 1.4111E+00 | -1.2929E+01 | 7.4409E+01 | -2.6665E+02 | 5.9423E+02 | -8.1253E+02 | 6.2632E+02 | -2.0599E+02 |
| 6 | -97.648 | -2.0504E-01 | 3.3605E-01 | -3.9348E+00 | 1.9589E+01 | -5.6427E+01 | 9.8802E+01 | -1.0509E+02 | 6.2566E+01 | -1.5824E+01 |
| 7 | 12.447 | 3.6615E-02 | -8.331E-01 | 3.45E+00 | -1.3536E+01 | 3.5039E+01 | -5.4209E+01 | 4.8295E+01 | -2.2735E+01 | 4.3608E+00 |
| 9 | -37.613 | -5.4775E-01 | 3.2667E-01 | 7.7335E-02 | -2.1367E-01 | 1.3343E-01 | -4.2995E-02 | 7.608E-03 | -6.7684E-04 | 2.1816E-05 |
| 10 | -4.6127 | -3.4555E-01 | 3.5519E-01 | -2.5945E-01 | 1.3424E-01 | -4.9058E-02 | 1.231E-02 | -2.0134E-03 | 1.9301E-04 | -8.1927E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.069 | mm | 0.0123 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
