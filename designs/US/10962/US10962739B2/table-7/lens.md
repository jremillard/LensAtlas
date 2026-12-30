# Wide-angle lens, 4 elements, 2.15 mm, f/2.25

- lens: US10962739B2/table-7
- source: US10962739B2
- example: Table 7, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.25
- half_field_deg: 50.52
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.15 mm at f/2.25, with a half field of
50.52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2073 | 0.5487 | 1.64 / 23.5 | element 1, asphere |
| 2 | 16.2914 | 0.4313 | air | asphere |
| 3 | infinity | 0.2001 | air | stop in the patent, stop |
| 4 | -13.9694 | 0.986 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -1.00877 | 0.2116 | air | 4 in the patent, asphere |
| 6 | -0.5252 | 0.3459 | 1.64 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | -0.7344 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.1793 | 0.6775 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 1.1165 | 0.6817 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.1233 | 3.6012E-02 | -7.7363E-03 | 1.1687E-02 | -8.9687E-03 | 2.4306E-03 | 5.413E-04 | -2.3742E-04 |
| 2 | 5 | 8.3804E-02 | -3.3726E-02 | -2.7503E-02 | 5.2194E-02 | -1.883E-02 | -3.7102E-03 | 2.1635E-03 |
| 4 | -99 | -1.5516E-01 | -4.3653E-02 | -5.9461E-01 | 9.6216E-01 | 1.41E-12 | 8.2685E-13 | -2.2703E-14 |
| 5 | -0.438 | -2.2284E-01 | 1.8191E-01 | 2.9004E-02 | -1.6856E-01 | 9.8037E-02 | 6.2261E-10 | 1.3983E-10 |
| 6 | -1.1023 | 7.3373E-02 | 3.8029E-04 | 1.8771E-01 | -5.5472E-02 | -1.4583E-02 | -2.2173E-02 | 6.2736E-03 |
| 7 | -1.1434 | -5.6954E-03 | 8.3664E-02 | -6.6584E-02 | 4.0734E-02 | -5.8777E-03 | -4.1634E-03 | 5.3386E-04 |
| 8 | -0.7406 | -2.1638E-01 | 4.2039E-02 | -1.004E-02 | 9.9142E-04 | 8.337E-05 | 9.2506E-06 | -5.1068E-06 |
| 9 | -0.8801 | -1.7237E-01 | 3.4721E-02 | -4.7304E-03 | 7.4963E-05 | 6.0811E-06 | 3.4355E-06 | -2.3461E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.12926). The
  patent means something else, or the number was misread.
