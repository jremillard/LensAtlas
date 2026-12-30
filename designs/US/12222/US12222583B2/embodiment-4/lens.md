# Miniature camera lens, 7 elements, 2.462 mm, f/2.64

- lens: US12222583B2/embodiment-4
- source: US12222583B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.462
- f_number: 2.64
- half_field_deg: 78.5
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 12 aspheric surfaces. The focal length is 2.462 mm at f/2.64, with a half field
of 78.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.589 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.974 | 0.8 | 1.918 / 44.52 | element 1 |
| 2 | 2.868 | 2.871 | air |  |
| 3 | -9.585 | 1.62 | 1.72 / 33 | element 2, asphere |
| 4 | -3.878 | 1.443 | air | asphere |
| 5 | 2.652 | 0.644 | 1.5357 / 57.89 | element 3, asphere |
| 6 | -3.955 | 0.05 | air | asphere |
| 7 | 16.42 | 0.36 | 1.661 / 20.53 | element 4, asphere |
| 8 | 3.214 | 0.878 | air | asphere |
| 9 | -11.646 | 0.35 | 1.661 / 20.53 | element 5, asphere |
| 10 | 779.502 | 0.089 | air | asphere |
| 11 | 8.189 | 0.867 | 1.5444 / 55.82 | element 6, asphere |
| 12 | -6.552 | 0.687 | air | asphere |
| 13 | 14.403 | 0.57 | 1.661 / 20.53 | element 7, asphere |
| 14 | 3.082 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.76 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -29.622 | -8.9988E-03 | 5.504E-04 | -4.0349E-04 | 3.0408E-04 | -1.4509E-04 | 4.0859E-05 | -6.808E-06 |
| 4 | -5.4685 | -5.0176E-03 | -6.2672E-04 | 6.8762E-04 | -3.9007E-04 | 1.4035E-04 | -3.3213E-05 | 5.0728E-06 |
| 5 | 1.8977 | 1.7202E-02 | -5.2564E-03 | 4.4939E-03 | -1.6339E-02 | 2.1719E-02 | -1.3393E-02 | 2.7735E-03 |
| 6 | -4.3159 | 1.2978E-02 | 3.7018E-02 | -9.8993E-02 | 1.1944E-01 | -7.4066E-02 | 2.0973E-02 | -2.2037E-03 |
| 7 | 21.464 | -6.0978E-02 | 8.7736E-02 | -1.4072E-01 | 1.6527E-01 | -1.0903E-01 | 3.3463E-02 | -1.5368E-03 |
| 8 | 0.471 | -5.4161E-02 | 6.2055E-02 | -2.9615E-02 | 1.3205E-02 | -1.1081E-04 | 1.742E-04 | -1.1262E-03 |
| 9 | 49.809 | 1.4409E-02 | -1.3723E-03 | 5.5993E-03 | -1.5146E-03 | -4.3264E-03 | 4.0364E-03 | -1.5618E-03 |
| 10 | -90 | -3.3865E-02 | 5.1193E-02 | -1.5691E-02 | -5.0318E-03 | 5.5741E-03 | -2.0233E-03 | 3.8241E-04 |
| 11 | -17.963 | -7.8374E-02 | 7.6884E-02 | -3.6742E-02 | 1.0268E-02 | -1.6601E-03 | 1.3241E-04 | -8.2644E-07 |
| 12 | 0.71888 | -4.5569E-02 | 2.749E-02 | -8.8865E-03 | 2.3535E-03 | -4.5051E-04 | 5.3542E-05 | -3.6867E-06 |
| 13 | -56.498 | -1.3204E-01 | 3.2179E-02 | 5.1382E-03 | -7.2476E-03 | 2.6496E-03 | -4.9366E-04 | 4.9922E-05 |
| 14 | -5.7278 | -9.3194E-02 | 3.7636E-02 | -1.0819E-02 | 2.1524E-03 | -2.9627E-04 | 2.7794E-05 | -1.6837E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 6.2147E-07 | -2.3564E-08 |
| 4 | -4.5433E-07 | 1.8332E-08 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -1.5001E-03 | 2.5502E-04 |
| 8 | 4.0481E-04 | -4.0909E-05 |
| 9 | 2.8469E-04 | -1.9924E-05 |
| 10 | -3.7255E-05 | 1.4709E-06 |
| 11 | -5.887E-07 | 2.7914E-08 |
| 12 | 1.3414E-07 | -1.9891E-09 |
| 13 | -2.6005E-06 | 5.4689E-08 |
| 14 | 5.8381E-08 | -8.6755E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.462 | mm | 0.00985 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -6.88 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
