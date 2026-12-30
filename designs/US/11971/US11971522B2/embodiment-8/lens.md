# Miniature camera lens, 6 elements, 6.18 mm

- lens: US11971522B2/embodiment-8
- source: US11971522B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.18
- f_number: not given
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.18 mm, with a half field of 18.5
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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.1009 | 0.6982 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | 229.8968 | 0.2152 | air | 2 in the patent, asphere |
| 4 | 2.6039 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.2572 | 0.134 | air | 4 in the patent, asphere |
| 6 | 2.1977 | 0.7938 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 4.9777 | 1.3011 | air | 6 in the patent, asphere |
| 8 | -3.1604 | 0.2281 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -1.4922 | 0.05 | air | 8 in the patent, asphere |
| 10 | -5.0556 | 0.405 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | 87.5545 | 0.1613 | air | 10 in the patent, asphere |
| 12 | -2.5182 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | -13.5908 | 0.4777 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.9256 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4739 | -0.001088 | -0.050415 | 0.15179 | -0.27399 | 0.29716 | -0.19702 | 0.077966 | -0.016903 | 0.0015458 |
| 3 | -99 | -0.0086087 | 0.023644 | -0.018554 | -0.071157 | 0.18757 | -0.19763 | 0.10846 | -0.030584 | 0.0035105 |
| 4 | -19.4454 | -0.089603 | 0.2447 | -0.70554 | 1.1578 | -1.1275 | 0.64869 | -0.20714 | 0.030582 | -0.0010203 |
| 5 | -4.0008 | -0.07866 | 0.5668 | -1.9076 | 3.7283 | -4.5748 | 3.5772 | -1.7373 | 0.48054 | -0.058171 |
| 6 | -2.3087 | -0.03827 | 0.23867 | -0.70647 | 1.1953 | -1.2488 | 0.81683 | -0.32399 | 0.070937 | -0.0065595 |
| 7 | -53.7786 | 0.0053261 | -0.031448 | -0.047344 | 0.16207 | -0.24763 | 0.23333 | -0.13566 | 0.043401 | -0.0057373 |
| 8 | 5.871 | 0.12873 | 0.033551 | -1.3183 | 3.5326 | -6.2833 | 7.1735 | -4.9138 | 1.8436 | -0.29086 |
| 9 | -15.3674 | 0.31946 | -0.54536 | 0.62154 | -1.4441 | 1.9908 | -1.1748 | 0.13341 | 0.13688 | -0.042033 |
| 10 | 14.3807 | 0.44052 | -1.4795 | 3.7274 | -7.207 | 8.9857 | -6.8366 | 3.0554 | -0.73517 | 0.07334 |
| 11 | -99 | -0.28422 | 0.2827 | -0.0052358 | -0.6199 | 0.95101 | -0.69533 | 0.27895 | -0.059426 | 0.0053211 |
| 12 | -4.3542 | -0.26324 | 0.30626 | 0.27772 | -0.99551 | 1.0831 | -0.62162 | 0.20207 | -0.03528 | 0.0025796 |
| 13 | -99 | -0.15201 | 0.22908 | -0.13993 | 0.0054693 | 0.038426 | -0.021096 | 0.0051117 | -0.00060564 | 2.8574e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.18 | mm | 0.13 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.2 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 6.7 | mm | 0.0536 | printed | lens table of Embodiment 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.05 | mm | 0.0404 | printed | lens table of Embodiment 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -7.79 | mm | 0.0623 | printed | lens table of Embodiment 8 in text.md |
| f_element6 | focal length of element 6 in air |  | -5.83 | mm | 0.0466 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.289 mm and the patent prints 6.18. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal lengths of the single lenses `f_element3`, `f_element4` differ from the table by up to
  0.8 %, because the indices are printed with two decimals only. With indices inside this rounding,
  the same for all lenses of this maker, they follow within 0.5 %.
