# Miniature camera lens, 4 elements, 3.04 mm

- lens: US11960059B2/example-1
- source: US11960059B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.04 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1606 | air | 0 in the patent, stop |
| 2 | 1.4418 | 0.7301 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -2709.3893 | 0.1544 | air | 2 in the patent, asphere |
| 4 | -8.7409 | 0.3145 | 1.65 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | 6.5108 | 0.3832 | air | 4 in the patent, asphere |
| 6 | -4.225 | 0.7586 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.708 | 0.1518 | air | 6 in the patent, asphere |
| 8 | 146.2394 | 0.3 | 1.56 / 38.8 | 7 in the patent, element 4, asphere |
| 9 | 0.7341 | 0.4146 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4229 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.8168 | 7.2866E-01 | -2.41E+00 | 6.8803E+00 | -1.3556E+01 | 1.5099E+01 | -7.3163E+00 | 0 |
| 3 | -50.4026 | -2.0344E-01 | -1.8575E-01 | 2.2806E-01 | -3.921E-01 | 8.4204E-01 | -7.3847E-01 | 0 |
| 4 | -2.0565 | -2.5403E-01 | -1.7681E-01 | 4.3399E-01 | 5.1446E-01 | -1.0714E+00 | 4.556E-01 | 0 |
| 5 | -9.3033 | -3.5039E-02 | 1.951E-02 | -5.1609E-02 | 9.6597E-01 | -1.4592E+00 | 7.7828E-01 | 0 |
| 6 | 4.6909 | 4.7412E-03 | -8.9438E-02 | -1.132E-01 | -1.1347E+00 | 5.1729E+00 | -9.3406E+00 | 8.1728E+00 |
| 7 | -4.5359 | -2.6715E-01 | 7.1094E-01 | -2.1289E+00 | 3.7707E+00 | 4.0481E+00 | 2.5376E+00 | -8.0632E-01 |
| 8 | 5.9985 | -1.0627E-01 | -2.4778E-01 | 3.9789E-01 | -2.6203E-01 | 1.0656E-01 | -2.9992E-02 | 5.6033E-03 |
| 9 | -5.817 | -1.7681E-01 | 1.0511E-01 | -4.561E-02 | 9.9957E-03 | 1.6614E-03 | -2.1138E-03 | 7.2542E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | -2.8308E+00 | 0 |
| 7 | 9.2285E-02 | 0 |
| 8 | -5.6212E-04 | 1.6782E-05 |
| 9 | -1.205E-04 | 8.1804E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.096 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.45 | mm | 0.0116 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | -1.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  1.43647). The patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: the table gives 2.964 mm and the patent prints 3.04. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
