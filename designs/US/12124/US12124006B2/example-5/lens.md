# Miniature camera lens, 6 elements, 2.41 mm

- lens: US12124006B2/example-5
- source: US12124006B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 2.26
- half_field_deg: 65.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.41 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1429 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.9809 | 0.3969 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.0826 | 0.8465 | air | asphere |
| 3 | 2.542 | 0.28 | 1.62 / 25.9 | element 2, asphere |
| 4 | 4.9853 | 0.2461 | air | asphere |
| 5 | 4.6734 | 0.8557 | 1.55 / 56.1 | element 3, asphere |
| 6 | -4.2393 | 0.1672 | air | asphere |
| 7 | 6.6511 | 0.28 | 1.67 / 19.2 | element 4, asphere |
| 8 | 6.7256 | 0.3076 | air | asphere |
| 9 | 19.2468 | 1.4208 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.0992 | 0.03 | air | asphere |
| 11 | 4.0268 | 0.6087 | 1.65 / 21.5 | element 6, asphere |
| 12 | 0.9012 | 0.5701 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -74.2415 | 1.2512E-01 | -7.499E-02 | 3.5399E-02 | -1.2032E-02 | 2.8094E-03 | -4.3669E-04 | 4.2911E-05 |
| 2 | -1 | 1.8974E-01 | -4.8046E-02 | -7.9711E-02 | 1.4294E-01 | -1.1271E-01 | 4.8125E-02 | -1.1522E-02 |
| 3 | -4.0021 | -1.5442E-02 | 8.3513E-03 | -4.3456E-01 | 1.3439E+00 | -2.6402E+00 | 3.3485E+00 | -2.5001E+00 |
| 4 | -3.124 | 1.2611E-02 | -2.1084E-01 | 1.1798E+00 | -5.4075E+00 | 1.5927E+01 | -2.9059E+01 | 3.2403E+01 |
| 5 | 8.7942 | 1.1194E-02 | -5.8032E-02 | 3.9031E-01 | -1.5392E+00 | 3.4335E+00 | -4.3925E+00 | 2.9103E+00 |
| 6 | 6.0962 | -1.6363E-01 | -9.9889E-02 | 3.896E-01 | -7.2639E-01 | 6.808E-01 | -1.3599E-01 | -2.9581E-01 |
| 7 | 34.5162 | -2.1284E-01 | -1.7339E-01 | 5.0566E-02 | 4.0602E-01 | -1.007E+00 | 1.0867E+00 | -5.939E-01 |
| 8 | 2.4655 | -3.9623E-02 | -2.1661E-01 | 3.2144E-01 | -2.2153E-01 | 6.3235E-02 | 1.0304E-02 | -1.0805E-02 |
| 9 | 77.0936 | 1.0603E-02 | -6.0782E-02 | 3.5363E-02 | 3.4181E-02 | -6.1975E-02 | 4.0473E-02 | -1.4235E-02 |
| 10 | -1.4594 | 1.6961E-01 | -2.4194E-01 | 2.1619E-01 | -1.431E-01 | 7.0459E-02 | -2.3307E-02 | 4.6968E-03 |
| 11 | -90 | -8.5479E-02 | -2.1372E-02 | 1.8119E-02 | 2.4469E-03 | -4.8657E-03 | 1.6961E-03 | -2.8267E-04 |
| 12 | -4.9276 | -7.1137E-02 | 2.7388E-02 | -8.1394E-03 | 1.8765E-03 | -3.2354E-04 | 3.8315E-05 | -2.8658E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.3987E-06 | 5.7748E-08 |
| 2 | 1.4633E-03 | -7.7097E-05 |
| 3 | 9.9575E-01 | -1.6409E-01 |
| 4 | -2.0109E+01 | 5.2927E+00 |
| 5 | -7.5572E-01 | 0 |
| 6 | 2.3336E-01 | -5.004E-02 |
| 7 | 1.3629E-01 | 0 |
| 8 | 1.9989E-03 | 0 |
| 9 | 2.6718E-03 | -2.0858E-04 |
| 10 | -5.1546E-04 | 2.3674E-05 |
| 11 | 2.4118E-05 | -8.6326E-07 |
| 12 | 1.2082E-07 | -2.1839E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.0628 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.3617). The
  patent means something else, or the number was misread.
- Focal length: the table gives 2.362 mm and the patent prints 2.41. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
