# Wide-angle lens, 7 elements, 2.32 mm

- lens: US11567295B2/example-1
- source: US11567295B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: not given
- half_field_deg: 75.14
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 2.32 mm, with a half
field of 75.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1001 behind surface 6, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 75.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.9331 | 0.8 | 1.76 / 52.32 | element 1 |
| 2 | 2.3979 | 1.5481 | air |  |
| 3 | 8.0081 | 0.6 | 1.55 / 56.11 | element 2, asphere |
| 4 | 4.3774 | 0.2113 | air | asphere |
| 5 | 6.0446 | 2.4525 | 1.84 / 42.73 | element 3 |
| 6 | -6.0446 | 0.2002 | air | conic |
| 7 | 3.036 | 0.8373 | 1.55 / 56.11 | element 4, asphere |
| 8 | -2.592 | 0.035 | air | asphere |
| 9 | -49.1867 | 0.4 | 1.67 / 20.37 | element 5, asphere |
| 10 | 2.1336 | 0.3223 | air | asphere |
| 11 | 8.023 | 0.6598 | 1.55 / 56.11 | element 6, asphere |
| 12 | -4.7114 | 0.9757 | air | asphere |
| 13 | 14.3669 | 0.5 | 1.55 / 56.11 | element 7, asphere |
| 14 | 2.4306 | 0.4268 | air | asphere |
| 15 | infinity | 0.21 | 1.53 / 55.77 |  |
| 16 | infinity | 0.3196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -23.2094 | -1.2263E-03 | -2.3126E-03 | -1.0594E-03 | 6.7679E-04 | -1.557E-04 | 1.7636E-05 | -7.5313E-07 |
| 4 | -33.0533 | 5.5978E-02 | -3.9373E-02 | 2.7506E-02 | -1.5167E-02 | 5.7062E-03 | -1.2376E-03 | 1.1729E-04 |
| 6 | 0.0899 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 3.541 | -6.7404E-03 | -4.7812E-02 | 1.5534E-01 | -3.7991E-01 | 4.8242E-01 | -3.291E-01 | 9.0173E-02 |
| 8 | -12.8428 | -2.6023E-02 | 4.0654E-02 | -2.5468E-01 | 4.3676E-01 | -4.4107E-01 | 2.4144E-01 | -5.4829E-02 |
| 9 | 30 | -6.4992E-02 | 1.6239E-01 | -5.0125E-01 | 7.8749E-01 | -7.4766E-01 | 3.9658E-01 | -8.6817E-02 |
| 10 | -9.8226 | -1.0675E-02 | 1.0169E-01 | -1.8354E-01 | 1.9636E-01 | -1.3057E-01 | 4.9964E-02 | -8.1778E-03 |
| 11 | 21.8647 | -4.5545E-02 | 7.5563E-02 | -1.085E-01 | 1.1484E-01 | -7.3959E-02 | 2.5692E-02 | -3.8699E-03 |
| 12 | -12.6371 | -3.4509E-02 | 2.5105E-02 | -4.1761E-03 | -1.1033E-02 | 1.4361E-02 | -5.8945E-03 | 7.8788E-04 |
| 13 | 2.369 | -1.627E-01 | 4.8215E-02 | 3.0547E-03 | -1.4744E-02 | 7.0183E-03 | -1.3162E-03 | 8.8359E-05 |
| 14 | -8.195 | -9.0086E-02 | 4.0185E-02 | -1.2929E-02 | 2.3546E-03 | -2.2752E-04 | 8.8986E-06 | 3.0959E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.30504). The
  patent means something else, or the number was misread.
