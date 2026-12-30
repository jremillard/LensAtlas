# Wide-angle lens, 4 elements, 1.51 mm

- lens: US11269159B2/embodiment-6
- source: US11269159B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: not given
- half_field_deg: 81.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.51 mm, with a half field
of 81.1 degrees.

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
- Half field: 81.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1068.439 | 0.8106 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.4792 | 1.2393 | air | asphere |
| 3 | 11.0136 | 0.7533 | 1.62 / 23.5 | element 2, asphere |
| 4 | 45.6866 | 0.1107 | air | asphere |
| 5 | infinity | 0.3494 | air | stop in the patent, stop |
| 6 | 5.6161 | 1.4764 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -2.8804 | 0.4712 | air | 6 in the patent, asphere |
| 8 | 1.8061 | 2 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 7.6725 | 0.6995 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.401 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.3757E-02 | -7.2283E-03 | 1.382E-03 | -1.6669E-04 | 1.2338E-05 | -5.0722E-07 | 8.8125E-09 |
| 2 | -0.7475 | 2.5422E-02 | 8.7594E-02 | -1.632E-01 | 1.4784E-01 | -7.5523E-02 | 2.0181E-02 | -2.1608E-03 |
| 3 | -43.611 | -3.7117E-02 | 1.113E-02 | -6.4491E-02 | 1.2129E-01 | -1.0089E-01 | 4.1578E-02 | -6.8791E-03 |
| 4 | 0 | -2.9738E-02 | -5.3272E-02 | 6.4035E-01 | -2.1272E+00 | 3.5357E+00 | -2.8668E+00 | 9.116E-01 |
| 6 | 10.7649 | -5.5391E-02 | 2.8572E-02 | -3.5312E-02 | 2.7512E-02 | -1.2867E-02 | 4.4917E-03 | -7.8006E-04 |
| 7 | -0.0069 | -1.0383E-01 | 3.3561E-02 | 2.4952E-02 | -5.5329E-02 | 3.931E-02 | -1.3183E-02 | 1.7516E-03 |
| 8 | -0.4098 | -9.9204E-02 | 4.8038E-02 | -2.624E-02 | 9.0335E-03 | -1.9715E-03 | 2.4638E-04 | -1.3575E-05 |
| 9 | -1.2053 | 5.0984E-02 | -1.9611E-02 | 4.8247E-03 | -1.4225E-03 | 3.4463E-04 | -4.6596E-05 | 2.5287E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.51943). The
  patent means something else, or the number was misread.
