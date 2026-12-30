# Miniature camera lens, 6 elements, 6.85 mm

- lens: US11531186B2/example-3
- source: US11531186B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.85
- f_number: not given
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Electronic imaging
device comprising two capturing devices". It has 6 elements and twelve aspheric surfaces. The focal
length is 6.85 mm, with a half field of 21 degrees. It is the long-focus lens of a phone with two
cameras.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.7883 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5015 | 0.9754 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.7115 | 0.1359 | air | asphere |
| 3 | 6.3114 | 0.228 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.423 | 0.475 | air | asphere |
| 5 | 12.8428 | 0.21 | 1.68 / 19.2 | element 3, asphere |
| 6 | 9.5762 | 0.2533 | air | asphere |
| 7 | 11.0581 | 0.21 | 1.55 / 56.1 | element 4, asphere |
| 8 | 6.0048 | 1.05 | air | asphere |
| 9 | -12.3848 | 0.22 | 1.55 / 56.1 | element 5, asphere |
| 10 | 4.8837 | 0.5493 | air | asphere |
| 11 | -6.7583 | 0.8925 | 1.67 / 20.3 | element 6, asphere |
| 12 | -5.5587 | 0.1876 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | plate |
| 14 | infinity | 0.252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1566 | 6.6329E-03 | -1.3368E-02 | 6.7197E-02 | -1.678E-01 | 2.566E-01 | -2.3817E-01 | 1.2992E-01 | -3.7617E-02 | 4.2887E-03 |
| 2 | -2.8948 | 1.2645E-02 | 1.2562E-02 | 1.166E-02 | -4.6947E-02 | 2.0716E-02 | 5.2088E-02 | -8.4998E-02 | 4.7152E-02 | -9.1326E-03 |
| 3 | 21.9462 | -4.4379E-02 | 1.5234E-01 | -3.172E-01 | 1.0142E+00 | -2.3778E+00 | 3.4399E+00 | -2.9619E+00 | 1.3802E+00 | -2.6493E-01 |
| 4 | 3.5094 | -6.9435E-02 | 3.2762E-01 | -1.3736E+00 | 5.2233E+00 | -9.321E+00 | 2.6633E+00 | 1.7133E+01 | -2.5577E+01 | 1.1497E+01 |
| 5 | 31.9074 | -3.7701E-02 | 1.3572E-01 | -8.1172E-01 | 4.5881E+00 | -1.2037E+01 | 1.7855E+01 | -1.4847E+01 | 5.7577E+00 | -4.9196E-01 |
| 6 | 28.576 | 3.4423E-02 | -1.1683E-02 | -4.4577E-01 | 4.0641E+00 | -1.1393E+01 | 1.7352E+01 | -1.3787E+01 | 3.611E+00 | 7.6646E-01 |
| 7 | 97.5149 | 7.9169E-02 | -5.3576E-01 | 1.4464E+00 | -2.8693E+00 | 5.2076E+00 | -6.324E+00 | 4.5948E+00 | -1.908E+00 | 3.6032E-01 |
| 8 | 20.4667 | 5.4039E-02 | -4.2222E-01 | 1.2123E+00 | -3.1851E+00 | 7.1837E+00 | -1.0983E+01 | 1.0464E+01 | -5.5422E+00 | 1.227E+00 |
| 9 | 99 | -1.4212E-01 | -4.5233E-02 | 4.783E-02 | 6.2255E-02 | -3.2348E-01 | 4.3162E-01 | -2.8468E-01 | 9.5114E-02 | -1.2676E-02 |
| 10 | -34.4045 | -6.6387E-02 | -7.1246E-02 | 1.7273E-01 | -2.3094E-01 | 1.9095E-01 | -9.9618E-02 | 3.1767E-02 | -5.6415E-03 | 4.2494E-04 |
| 11 | -75.0192 | -1.141E-02 | 7.6929E-03 | -2.6028E-03 | 2.5683E-03 | -1.4896E-03 | 4.3725E-04 | -7.15E-05 | 6.4553E-06 | -2.6012E-07 |
| 12 | -10 | -3.5707E-02 | 8.2019E-03 | -5.1857E-03 | 1.0203E-03 | 9.8704E-04 | -5.2031E-04 | 9.8654E-05 | -8.1816E-06 | 2.3571E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.85 | mm | 0.15 | printed | table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 6.718 mm and the patent prints 6.85. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding (1.517, 1.547,
  1.666, 1.677), taken from the printed focal lengths of the single lenses, it is 6.819 mm.
- Real rays at 60 % of the aperture meet within 3.9 micrometers up to 85 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
