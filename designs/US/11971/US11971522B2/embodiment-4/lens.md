# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11971522B2/embodiment-4
- source: US11971522B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including six lenses of +−++−−, +−+−+−, +−−+−−, +−+++−, or +−++−+ refractive powers". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half field of 17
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
- Half field: 17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | 0 in the patent, stop |
| 2 | 2.0098 | 0.8859 | 1.53 / 56 | 1 in the patent, element 1, asphere |
| 3 | -17.462 | 0.0682 | air | 2 in the patent, asphere |
| 4 | 3.1104 | 0.2 | 1.61 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | 1.5731 | 0.1593 | air | 4 in the patent, asphere |
| 6 | 3.1552 | 0.6865 | 1.53 / 56 | 5 in the patent, element 3, asphere |
| 7 | 2.8993 | 1.2996 | air | 6 in the patent, asphere |
| 8 | -3.5032 | 0.2331 | 1.53 / 56 | 7 in the patent, element 4, asphere |
| 9 | -1.5002 | 0.1293 | air | 8 in the patent, asphere |
| 10 | -6.2176 | 0.3 | 1.61 / 26.6 | 9 in the patent, element 5, asphere |
| 11 | -14.7306 | 0.0693 | air | 10 in the patent, asphere |
| 12 | -4.3498 | 0.2 | 1.53 / 56 | 11 in the patent, element 6, asphere |
| 13 | 7.655 | 0.5542 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 1.0047 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4421 | -0.009349 | -0.036196 | 0.12064 | -0.22522 | 0.25293 | -0.17765 | 0.076469 | -0.018524 | 0.0019409 |
| 3 | 99 | -0.19266 | 0.61942 | -1.2058 | 1.5754 | -1.389 | 0.81366 | -0.303 | 0.064826 | -0.0060456 |
| 4 | -26.4405 | -0.12226 | 0.3068 | -0.91032 | 1.7616 | -2.1348 | 1.6293 | -0.76642 | 0.20409 | -0.023616 |
| 5 | -3.1641 | 0.16462 | -0.23784 | -0.88045 | 3.7504 | -6.502 | 6.4634 | -3.8507 | 1.2838 | -0.18411 |
| 6 | 0.3792 | 0.13859 | -0.13025 | -0.6862 | 2.3862 | -3.7588 | 3.5466 | -2.0736 | 0.69485 | -0.10145 |
| 7 | -21.612 | 0.071653 | -0.15298 | 0.074639 | 0.21847 | -0.54481 | 0.5899 | -0.35516 | 0.11436 | -0.015276 |
| 8 | 7.4154 | 0.15881 | -0.059749 | -0.32684 | -1.2005 | 5.4682 | -9.4387 | 8.704 | -4.2265 | 0.84615 |
| 9 | -19.3453 | -0.021842 | 1.4921 | -6.1066 | 11.997 | -14.609 | 11.496 | -5.6341 | 1.5475 | -0.1803 |
| 10 | 19.0987 | 0.27609 | -0.2884 | -0.36545 | 0.58284 | -0.050618 | -0.3986 | 0.35625 | -0.14319 | 0.02419 |
| 11 | 91.6655 | -0.27807 | 0.64453 | -1.5454 | 2.3317 | -2.2164 | 1.3522 | -0.52618 | 0.12034 | -0.012286 |
| 12 | -63.2884 | -0.16721 | -0.039015 | 0.59769 | -0.73043 | 0.39942 | -0.098818 | 0.0033773 | 0.0029451 | -0.00039147 |
| 13 | 20.7263 | 0.019602 | -0.4433 | 1.2789 | -1.969 | 1.8458 | -1.082 | 0.38732 | -0.077301 | 0.006578 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.11 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.43 | mm | 0.0274 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.46 | mm | 0.0437 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | -1007.79 | mm | 8.06 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 4.72 | mm | 0.0378 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -17.8 | mm | 0.142 | printed | lens table of Embodiment 4 in text.md |
| f_element6 | focal length of element 6 in air |  | -5.17 | mm | 0.0414 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.174 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal lengths of the single lenses `f_element3`, `f_element4` differ from the table by up to
  5.3 %, because the indices are printed with two decimals only. With indices inside this rounding,
  the same for all lenses of this maker, they follow within 0.5 %.
