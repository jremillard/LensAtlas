# Miniature camera lens, 6 elements, 5.63 mm, f/1.7

- lens: US11914110B2/embodiment-2
- source: US11914110B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.63
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Photographic optical
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.63 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2728 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.79.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2234 | 1.1062 | 1.55 / 56.1 | element 1, asphere |
| 2 | 15.8704 | 0.1053 | air | asphere |
| 3 | 6.0882 | 0.2708 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.2488 | 0.438 | air | asphere |
| 5 | 15.4408 | 0.5819 | 1.54 / 55.7 | element 3, asphere |
| 6 | 35.747 | 0.2376 | air | asphere |
| 7 | -21.0701 | 0.5227 | 1.67 / 20.4 | element 4, asphere |
| 8 | 9263.2776 | 0.3341 | air | asphere |
| 9 | 25.4006 | 1.0325 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.6813 | 0.3388 | air | asphere |
| 11 | -2.6979 | 0.4204 | 1.54 / 55.7 | element 6, asphere |
| 12 | 2.6017 | 0.3208 | air | asphere |
| 13 | infinity | 0.1621 | 1.52 / 64.2 |  |
| 14 | infinity | 0.789236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0611 | -0.00086839 | 0.0017656 | -0.0012418 | -0.00077395 | 0.0018774 | -0.0015028 | 0.00060968 | -0.00012917 | 1.1026e-05 |
| 2 | -97.6212 | -0.027923 | 0.038825 | -0.029775 | 0.010943 | 0.00094871 | -0.0031714 | 0.0015118 | -0.0003277 | 2.8216e-05 |
| 3 | -8.3818 | -0.055905 | 0.066006 | -0.017672 | -0.047091 | 0.081484 | -0.065346 | 0.029927 | -0.0074789 | 0.0007962 |
| 4 | -1.4864 | -0.032614 | 0.030067 | 0.062132 | -0.21587 | 0.34338 | -0.32635 | 0.1886 | -0.061117 | 0.0085692 |
| 5 | -88.9467 | -0.025235 | -0.02032 | 0.093531 | -0.27693 | 0.46108 | -0.46713 | 0.28295 | -0.094468 | 0.013401 |
| 6 | 96.1952 | -0.034772 | -0.027625 | 0.078933 | -0.14204 | 0.14785 | -0.098975 | 0.041494 | -0.009791 | 0.00099344 |
| 7 | -92.0913 | -0.065684 | 0.016684 | -0.018634 | 0.02431 | -0.020087 | 0.0054894 | 0.001942 | -0.0013021 | 0.00018511 |
| 8 | -99 | -0.065286 | 0.01997 | -0.020365 | 0.023511 | -0.016628 | 0.0070431 | -0.0017037 | 0.00021562 | -1.1058e-05 |
| 9 | -95.2008 | -0.029729 | 0.0076138 | -0.023739 | 0.023017 | -0.012598 | 0.0043051 | -0.00091596 | 0.0001104 | -5.6708e-06 |
| 10 | -5.467 | -0.020793 | 0.010705 | -0.014037 | 0.0079693 | -0.0022681 | 0.00037211 | -3.647e-05 | 2.0125e-06 | -4.863e-08 |
| 11 | -6.0075 | -0.027438 | -0.017458 | 0.012274 | -0.0030139 | 0.0004055 | -3.2828e-05 | 1.5963e-06 | -4.2914e-08 | 4.8797e-10 |
| 12 | -15.1161 | -0.036071 | 0.0083754 | -0.001247 | 6.7244e-05 | 9.1734e-06 | -2.1142e-06 | 1.7598e-07 | -6.8108e-09 | 9.9945e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.63 | mm | 0.09 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -10.86 | mm | 0.0869 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 50.14 | mm | 0.401 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -31.52 | mm | 0.252 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 2.93 | mm | 0.0234 | printed | lens table of Embodiment 2 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal length of the single lens `f_element5` differs from the table by 0.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
- Focal length: the table gives 5.552 mm and the patent prints 5.63. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
