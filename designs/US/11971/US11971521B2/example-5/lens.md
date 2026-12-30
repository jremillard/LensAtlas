# Miniature camera lens, 4 elements, 1.78 mm

- lens: US11971521B2/example-5
- source: US11971521B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: not given
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.78 mm, with a half field of 41.9
degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0842 | air | 0 in the patent, stop |
| 2 | 1.41 | 0.1878 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.0307 | 0.1053 | air | 2 in the patent, asphere |
| 4 | 1.6012 | 0.772 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -2.5644 | 0.2152 | air | 4 in the patent, asphere |
| 6 | -0.8933 | 0.4737 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -0.9377 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.0052 | 0.4061 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.9236 | 0.423 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.2837 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.1119 | 6.9298E-01 | -5.467E+00 | 2.8499E+01 | -1.0888E+02 | 2.8614E+02 | -5.0317E+02 | 5.6586E+02 |
| 3 | -6.5501 | 1.5562E-01 | -2.0331E+00 | 1.1861E+01 | -5.77E+01 | 1.8868E+02 | -4.0074E+02 | 5.1986E+02 |
| 4 | -21.0715 | 4.7824E-01 | -2.2518E+00 | 7.2487E+00 | -1.6553E+01 | 1.3194E+01 | 3.2668E+01 | -1.0708E+02 |
| 5 | 2.1947 | -1.8422E-01 | 7.009E-01 | -4.2121E+00 | 1.4244E+01 | -3.1049E+01 | 4.2572E+01 | -3.4818E+01 |
| 6 | -2.5662 | -1.1458E-03 | -1.2761E+00 | 5.2697E+00 | -1.3598E+01 | 2.4424E+01 | -2.7466E+01 | 1.8212E+01 |
| 7 | -14.0352 | -1.6945E+00 | 7.0638E+00 | -2.1474E+01 | 4.5433E+01 | -6.4323E+01 | 6.0172E+01 | -3.5808E+01 |
| 8 | -5.5638 | 1.0915E-01 | -3.3736E-01 | 2.2921E-03 | 1.5989E+00 | -4.7612E+00 | 7.0327E+00 | -5.83E+00 |
| 9 | -0.6087 | -3.0313E-01 | -3.3438E-01 | 1.3986E+00 | -2.6731E+00 | 2.9894E+00 | -2.0541E+00 | 8.4638E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.6991E+02 | 1.0744E+02 |
| 3 | -3.7274E+02 | 1.1381E+02 |
| 4 | 1.1611E+02 | -4.4085E+01 |
| 5 | 1.5334E+01 | -2.7493E+00 |
| 6 | -6.5135E+00 | 9.695E-01 |
| 7 | 1.2256E+01 | -1.8271E+00 |
| 8 | 2.5762E+00 | -4.7652E-01 |
| 9 | -1.9072E-01 | 1.7823E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -8.79 | mm | 0.0703 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | 1.68 | mm | 0.0134 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 13.42 | mm | 0.107 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 19.29 | mm | 0.154 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.79388),
  `f_element3` (calculated 13.2044), `f_element4` (calculated 19.5552). The patent means something
  else, or the number was misread.
