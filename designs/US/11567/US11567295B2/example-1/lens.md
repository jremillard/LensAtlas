# Wide-angle lens, 7 elements, 2.32 mm, f/2.5

- lens: US11567295B2/example-1
- source: US11567295B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.5
- half_field_deg: 75.14
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 10 aspheric surfaces. The focal length is 2.32 mm at f/2.5, with a
half field of 75.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1103 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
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
| 6 | -6.0446 | 0.2002 | air |  |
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
| 3 | -23.2094 | -0.0012263 | -0.0023126 | -0.0010594 | 0.00067679 | -0.0001557 | 1.7636e-05 | -7.5313e-07 |
| 4 | -33.0533 | 0.055978 | -0.039373 | 0.027506 | -0.015167 | 0.0057062 | -0.0012376 | 0.00011729 |
| 7 | 3.541 | -0.0067404 | -0.047812 | 0.15534 | -0.37991 | 0.48242 | -0.3291 | 0.090173 |
| 8 | -12.8428 | -0.026023 | 0.040654 | -0.25468 | 0.43676 | -0.44107 | 0.24144 | -0.054829 |
| 9 | 30 | -0.064992 | 0.16239 | -0.50125 | 0.78749 | -0.74766 | 0.39658 | -0.086817 |
| 10 | -9.8226 | -0.010675 | 0.10169 | -0.18354 | 0.19636 | -0.13057 | 0.049964 | -0.0081778 |
| 11 | 21.8647 | -0.045545 | 0.075563 | -0.1085 | 0.11484 | -0.073959 | 0.025692 | -0.0038699 |
| 12 | -12.6371 | -0.034509 | 0.025105 | -0.0041761 | -0.011033 | 0.014361 | -0.0058945 | 0.00078788 |
| 13 | 2.369 | -0.1627 | 0.048215 | 0.0030547 | -0.014744 | 0.0070183 | -0.0013162 | 8.8359e-05 |
| 14 | -8.195 | -0.090086 | 0.040185 | -0.012929 | 0.0023546 | -0.00022752 | 8.8986e-06 | 3.0959e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.017 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 2.305 mm and the patent prints 2.32. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
