# Miniature camera lens, 4 elements, 1.78 mm, f/1.13

- lens: US11971521B2/example-5
- source: US11971521B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.78
- f_number: 1.13
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.78 mm at f/1.13, with a half field
of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -24.1119 | 0.69298 | -5.467 | 28.499 | -108.88 | 286.14 | -503.17 | 565.86 | -369.91 | 107.44 |
| 3 | -6.5501 | 0.15562 | -2.0331 | 11.861 | -57.7 | 188.68 | -400.74 | 519.86 | -372.74 | 113.81 |
| 4 | -21.0715 | 0.47824 | -2.2518 | 7.2487 | -16.553 | 13.194 | 32.668 | -107.08 | 116.11 | -44.085 |
| 5 | 2.1947 | -0.18422 | 0.7009 | -4.2121 | 14.244 | -31.049 | 42.572 | -34.818 | 15.334 | -2.7493 |
| 6 | -2.5662 | -0.0011458 | -1.2761 | 5.2697 | -13.598 | 24.424 | -27.466 | 18.212 | -6.5135 | 0.9695 |
| 7 | -14.0352 | -1.6945 | 7.0638 | -21.474 | 45.433 | -64.323 | 60.172 | -35.808 | 12.256 | -1.8271 |
| 8 | -5.5638 | 0.10915 | -0.33736 | 0.0022921 | 1.5989 | -4.7612 | 7.0327 | -5.83 | 2.5762 | -0.47652 |
| 9 | -0.6087 | -0.30313 | -0.33438 | 1.3986 | -2.6731 | 2.9894 | -2.0541 | 0.84638 | -0.19072 | 0.017823 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.016 | printed | lens table of Example 5 in text.md |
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
- Focal length: the table gives 1.794 mm and the patent prints 1.78. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lenses `f_element3`, `f_element4` differ from the table by up to
  1.7 %, because the indices are printed with two decimals only. With indices inside this rounding,
  the same for all lenses of this maker, they follow within 0.2 %.
