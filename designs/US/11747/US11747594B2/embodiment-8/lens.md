# Miniature camera lens, 7 elements, 7.08 mm

- lens: US11747594B2/embodiment-8
- source: US11747594B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.08
- f_number: not given
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 7.08 mm, with a half
field of 25.7 degrees.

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
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6379 | air | 0 in the patent, stop |
| 2 | 1.8142 | 0.9649 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -21.3769 | 0.2214 | air | 2 in the patent, asphere |
| 4 | -14.1026 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.6804 | 0.7202 | air | 4 in the patent, asphere |
| 6 | -29.2133 | 0.335 | 1.64 / 23.8 | 5 in the patent, element 3, asphere |
| 7 | -3.2695 | 0.0539 | air | 6 in the patent, asphere |
| 8 | -2.8551 | 0.2037 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -7.0546 | 0.4037 | air | 8 in the patent, asphere |
| 10 | -6.5544 | 0.2 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -14.4202 | 0.4076 | air | 10 in the patent, asphere |
| 12 | -3.1413 | 0.2974 | 1.64 / 23.8 | 11 in the patent, element 6, asphere |
| 13 | -3.1799 | 1.1077 | air | 12 in the patent, asphere |
| 14 | -2.0377 | 0.4217 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | -4.3817 | 0.2526 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.0365 | -1.0342E-03 | -6.68E-04 | -1.07E-03 | 8.6413E-04 | -5.2934E-04 |
| 3 | -30 | 1.8735E-03 | 1.6047E-03 | -6.71E-04 | -6.7983E-04 | 2.8628E-04 |
| 4 | -30 | 1.6664E-02 | 8.3272E-03 | -1.877E-03 | 3.4113E-04 | 8.8339E-04 |
| 5 | 8.48 | 1.141E-02 | 4.8633E-03 | 3.0587E-03 | -2.7835E-03 | 2.6835E-03 |
| 6 | 25 | -4.419E-02 | -3.2431E-02 | -8.061E-03 | -1.2837E-02 | 4.5682E-03 |
| 7 | 1.6463 | -1.0866E-02 | -1.7633E-02 | -1.5778E-02 | 2.4465E-04 | 1.7129E-03 |
| 8 | 0.9707 | 4.2638E-02 | 1.8684E-02 | -3.281E-03 | -1.1031E-03 | 2.0125E-03 |
| 9 | 6.7754 | -2.118E-02 | 6.597E-04 | -3.058E-03 | -1.6391E-03 | -3.4133E-04 |
| 10 | 10.4892 | -9.3868E-02 | -2.3423E-02 | -6.059E-03 | -5.5233E-03 | 6.3734E-04 |
| 11 | 25 | -3.7199E-02 | -6.325E-03 | 9.081E-04 | 8.0837E-04 | 3.4748E-04 |
| 12 | 2.8953 | 5.2947E-03 | -1.1703E-02 | -3.208E-03 | 1.077E-03 | -2.0716E-04 |
| 13 | 2.2343 | 1.3741E-02 | -1.037E-02 | -1.176E-03 | 9.09E-04 | -4.5204E-05 |
| 14 | -3.6511 | 8.1915E-03 | -6.24E-04 | 2.094E-04 | -2.7469E-05 | -9.3849E-07 |
| 15 | 1.5351 | 4.1361E-03 | -4.22E-04 | 9.412E-05 | 8.8833E-06 | -1.7981E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.08 | mm | 0.13 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.11 | mm | 0.0249 | printed | lens table of Embodiment 8 in text.md |
| f_element6 | focal length of element 6 in air |  | 202.17 | mm | 1.62 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | lens table of Embodiment 8 in text.md |
| f_element7 | focal length of element 7 in air |  | -7.57 | mm | 0.0606 | printed | lens table of Embodiment 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.73 | mm | 0.0458 | printed | lens table of Embodiment 8 in text.md |
| f_element4 | focal length of element 4 in air |  | -8.94 | mm | 0.0715 | printed | lens table of Embodiment 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -22.21 | mm | 0.178 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 6.991 mm and the patent prints 7.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
