# Wide-angle lens, 4 elements, 1.38 mm

- lens: US11269159B2/embodiment-1
- source: US11269159B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: not given
- half_field_deg: 80.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.38 mm, with a half field
of 80.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 80.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4282 | 0.8065 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.1723 | 1.3243 | air | asphere |
| 3 | 11.0338 | 0.5 | 1.62 / 23.5 | element 2, asphere |
| 4 | 12.495 | 0.2807 | air | asphere |
| 5 | infinity | 0.2205 | air | stop in the patent, stop |
| 6 | 6.5175 | 1.4029 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.8609 | 0.7661 | air | 6 in the patent, asphere |
| 8 | 2.4306 | 2 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 2012.694 | 0.6743 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3759 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3881E-02 | -1.0376E-02 | 2.3068E-03 | -3.0035E-04 | 2.3028E-05 | -9.5925E-07 | 1.6728E-08 |
| 2 | -1.1059 | 5.558E-02 | 6.7232E-02 | -1.539E-01 | 1.2259E-01 | -5.3244E-02 | 1.1872E-02 | -1.0351E-03 |
| 3 | -67.5639 | -6.0199E-02 | 1.2438E-02 | -3.6378E-02 | 7.0939E-02 | -4.7642E-02 | 1.4781E-02 | -1.8372E-03 |
| 4 | 0 | -5.5698E-02 | 2.4854E-01 | -9.5137E-01 | 2.3584E+00 | -3.0815E+00 | 2.0701E+00 | -5.3969E-01 |
| 6 | 18.6778 | -6.3203E-02 | 7.6266E-02 | -1.4136E-01 | 1.5507E-01 | -9.9525E-02 | 3.7971E-02 | -6.5824E-03 |
| 7 | -1.4392 | -6.0869E-02 | 1.8807E-02 | -2.3483E-02 | 1.1263E-02 | 2.4715E-03 | -4.6087E-03 | 1.2545E-03 |
| 8 | -0.0393 | -3.8045E-02 | 1.5354E-02 | -1.1502E-02 | 4.6124E-03 | -1.0751E-03 | 1.2745E-04 | -5.5876E-06 |
| 9 | 0 | 9.211E-02 | -5.0657E-02 | 2.342E-02 | -8.2491E-03 | 1.8216E-03 | -2.2155E-04 | 1.1284E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.38882). The
  patent means something else, or the number was misread.
