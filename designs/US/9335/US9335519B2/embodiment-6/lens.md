# Wide-angle lens, 6 elements, 3.408 mm, f/2.4

- lens: US9335519B2/embodiment-6
- source: US9335519B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.408
- f_number: 2.4
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.408 mm at
f/2.4, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.049075 | air | stop |
| 2 | 4.36709 | 0.565298 | 1.54 / 59.7 | element 1, asphere |
| 3 | -6.22459 | 0.455123 | air | asphere |
| 4 | -1.67755 | 0.3 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.00113 | 0.131099 | air | asphere |
| 6 | 2.54091 | 0.504638 | 1.565 / 58 | element 3, asphere |
| 7 | 5.49636 | 0.30522 | air | asphere |
| 8 | -10.94147 | 1.236575 | 1.565 / 58 | element 4, asphere |
| 9 | -0.85934 | 0.242288 | air | asphere |
| 10 | -0.60691 | 0.307007 | 1.64 / 23.3 | element 5, asphere |
| 11 | -0.66763 | 0.05 | air | asphere |
| 12 | 128.77411 | 0.356193 | 1.607 / 26.6 | element 6, asphere |
| 13 | 1.01884 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.452186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -16.193093 | -7.16917E-03 | -4.3357E-02 | 2.88142E-02 | -5.85885E-02 | 0 | 0 |
| 3 | 34.187472 | -4.37691E-02 | -3.56209E-02 | -4.59983E-04 | -1.76737E-02 | 0 | 0 |
| 4 | 0.05653 | 4.61719E-02 | -8.1205E-02 | -3.26101E-03 | -8.73214E-03 | 0 | 0 |
| 5 | -0.050808 | -6.60264E-03 | -2.5433E-02 | -9.79142E-04 | 3.28157E-04 | 0 | 0 |
| 6 | -8.379665 | -7.65116E-03 | -4.63733E-03 | -1.66102E-03 | -1.83018E-04 | 0 | 0 |
| 7 | -4.334319 | -1.20958E-02 | -5.2056E-03 | 1.3153E-04 | -2.9557E-04 | 0 | 0 |
| 8 | 23.910169 | -2.9463E-02 | 8.64431E-03 | 7.74186E-04 | -3.41519E-04 | 1.07043E-05 | 4.73847E-06 |
| 9 | -3.794206 | -1.58922E-02 | -3.23671E-03 | 1.01411E-04 | 2.10481E-05 | -1.13772E-05 | 5.44197E-06 |
| 10 | -2.479933 | -7.24485E-03 | -3.90547E-04 | -1.15133E-03 | 1.24894E-04 | 0 | 0 |
| 11 | -2.15484 | -4.53366E-03 | 1.29055E-03 | 3.84941E-05 | 1.30298E-04 | -1.16815E-05 | 2.30432E-06 |
| 12 | -42.846816 | -5.68333E-03 | -6.62824E-03 | 9.24076E-04 | -4.84652E-05 | 0 | 0 |
| 13 | -4.643531 | -2.51425E-02 | 5.49868E-03 | -1.11772E-03 | 1.16324E-04 | -5.9833E-06 | 1.15439E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4081 | mm | 0.0136 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.843 | mm | 0.0387 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.878 | mm | 0.063 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.581 | mm | 0.0126 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.694 | mm | 0.0136 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 45 deg | 3.4081 | mm | 0.0682 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 3.48142): the printed height is that without distortion.
