# Miniature camera lens, 7 elements, 4.63 mm, f/1.8

- lens: US12105260B2/example-3
- source: US12105260B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.8
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 4.63 mm at f/1.8, with a
half field of 43.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4454 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0404 | 0.5129 | 1.55 / 56.11 | element 1, asphere |
| 2 | 3.9142 | 0.4112 | air | asphere |
| 3 | 4.3948 | 0.2765 | 1.67 / 20.37 | element 2, asphere |
| 4 | 3.3487 | 0.1159 | air | asphere |
| 5 | 8.196 | 0.4 | 1.55 / 56.11 | element 3, asphere |
| 6 | -13.158 | 0.3038 | air | asphere |
| 7 | -3.3964 | 0.4223 | 1.68 / 19.25 | element 4, asphere |
| 8 | -7.3628 | 0.1074 | air | asphere |
| 9 | 8.3244 | 0.45 | 1.61 / 28.31 | element 5, asphere |
| 10 | -4.7275 | 0.5272 | air | asphere |
| 11 | 2.395 | 0.3511 | 1.67 / 20.37 | element 6, asphere |
| 12 | 2.1352 | 0.8051 | air | asphere |
| 13 | -3.1727 | 0.35 | 1.62 / 25.92 | element 7, asphere |
| 14 | -400 | 0.1308 | air | asphere |
| 15 | infinity | 0.2343 | 1.52 / 64.2 |  |
| 16 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2704 | -4.8664E-03 | -2.8925E-03 | 1.2974E-02 | -3.2017E-02 | 5.3838E-02 | -5.5334E-02 | 3.2888E-02 |
| 2 | 0.2749 | -1.1626E-02 | -4.339E-02 | 1.9539E-01 | -4.8488E-01 | 7.2849E-01 | -6.7133E-01 | 3.6931E-01 |
| 3 | -4.101 | -8.1632E-02 | -6.0587E-03 | -5.3651E-03 | 7.1243E-02 | -1.5741E-01 | 1.8687E-01 | -1.2711E-01 |
| 4 | 0.2729 | -7.2079E-02 | -3.2309E-03 | -2.8217E-02 | 1.0753E-01 | -1.5381E-01 | 1.3619E-01 | -7.5451E-02 |
| 5 | -1.1709 | -5.432E-03 | 1.0978E-02 | -8.5857E-02 | 1.9161E-01 | -2.3774E-01 | 1.8822E-01 | -9.357E-02 |
| 6 | 61.4065 | -1.845E-02 | -1.9538E-02 | 9.2408E-02 | -1.8334E-01 | 2.1676E-01 | -1.4893E-01 | 5.2866E-02 |
| 7 | 0.3434 | -2.5005E-02 | -1.3296E-01 | 4.4128E-01 | -7.533E-01 | 8.2776E-01 | -5.9061E-01 | 2.5954E-01 |
| 8 | 18.9398 | -8.8758E-02 | -1.8051E-03 | 8.1985E-02 | -1.0869E-01 | 9.6908E-02 | -6.1203E-02 | 2.4435E-02 |
| 9 | -18.9817 | -2.7254E-02 | -6.9672E-03 | -1.684E-03 | 1.8041E-02 | -1.9265E-02 | 9.7839E-03 | -2.8416E-03 |
| 10 | -63.7943 | -2.2137E-02 | 3.2554E-02 | -4.8158E-02 | 3.9056E-02 | -1.8757E-02 | 5.4699E-03 | -9.586E-04 |
| 11 | -5.7946 | -3.2521E-02 | -1.5122E-02 | 2.0028E-02 | -2.0162E-02 | 1.1197E-02 | -3.5303E-03 | 6.3422E-04 |
| 12 | -6.0874 | -2.4738E-02 | 6.5119E-03 | -1.2699E-02 | 7.3995E-03 | -2.2657E-03 | 4.0902E-04 | -4.318E-05 |
| 13 | -1.248 | -3.5482E-02 | 1.749E-02 | -4.9314E-03 | 1.3802E-03 | -2.9504E-04 | 4.0866E-05 | -3.4578E-06 |
| 14 | -80 | -2.7084E-02 | 8.5246E-03 | -2.5716E-03 | 7.4588E-04 | -1.4786E-04 | 1.7863E-05 | -1.2667E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.0219E-02 | 1.2604E-03 |
| 2 | -1.1089E-01 | 1.3876E-02 |
| 3 | 4.6173E-02 | -7.0589E-03 |
| 4 | 2.3372E-02 | -3.1274E-03 |
| 5 | 2.7248E-02 | -3.5904E-03 |
| 6 | -6.2305E-03 | -4.5696E-04 |
| 7 | -6.3163E-02 | 6.4831E-03 |
| 8 | -5.3608E-03 | 4.8984E-04 |
| 9 | 4.6572E-04 | -3.3303E-05 |
| 10 | 9.5454E-05 | -4.3001E-06 |
| 11 | -6.0255E-05 | 2.3463E-06 |
| 12 | 2.4474E-06 | -5.7144E-08 |
| 13 | 1.6332E-07 | -3.3116E-09 |
| 14 | 4.8683E-08 | -7.8598E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.60994). The
  patent means something else, or the number was misread.
