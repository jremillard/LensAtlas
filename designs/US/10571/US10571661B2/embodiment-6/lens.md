# Miniature camera lens, 8 elements, 4.4 mm, f/1.48

- lens: US10571661B2/embodiment-6
- source: US10571661B2
- example: Embodiment 6, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 1.48
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 4.4 mm at f/1.48, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 2.289 | 0.653 | 1.535 / 55.4 | element 1, asphere |
| 3 | 4.328 | 0.032 | air | asphere |
| 4 | 2.919 | 0.2 | 1.664 / 19.8 | element 2, asphere |
| 5 | 2.171 | 0.216 | air | asphere |
| 6 | 2.362 | 0.484 | 1.528 / 55.7 | element 3, asphere |
| 7 | 5.822 | 0.038 | air | asphere |
| 8 | infinity | 0.408 | air |  |
| 9 | 299.924 | 0.292 | 1.669 / 19.4 | element 4, asphere |
| 10 | 12.005 | 0.165 | air | asphere |
| 11 | -5.142 | 0.509 | 1.536 / 55.9 | element 5, asphere |
| 12 | -1.952 | 0.078 | air | asphere |
| 13 | 5.078 | 0.379 | 1.669 / 19.4 | element 6, asphere |
| 14 | 3.691 | 0.606 | air | asphere |
| 15 | 1.313 | 0.38 | 1.513 / 55.5 | element 7, asphere |
| 16 | 0.943 | 0.412 | air | asphere |
| 17 | -73.141 | 0.423 | 1.585 / 32.8 | element 8, asphere |
| 18 | -105.51 | 0.24 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14779 | -1.6388E-03 | 2.0932E-03 | -8.8976E-03 | 6.1335E-03 | -3.0576E-03 | 4.4047E-04 | 0 |
| 3 | -1.1621 | -2.9488E-02 | -3.0149E-02 | 2.2668E-02 | -7.2569E-03 | 6.4819E-04 | 0 | 0 |
| 4 | -26.72 | 1.115E-02 | -7.6152E-02 | 8.7425E-02 | -4.3637E-02 | 1.2379E-02 | -1.6036E-03 | 0 |
| 5 | -12.243 | 2.2211E-04 | -1.8583E-02 | 2.1139E-02 | 3.5214E-03 | -7.5283E-03 | 2.1279E-03 | 0 |
| 6 | -9.3304 | 3.3459E-02 | -5.5863E-02 | 3.1382E-02 | -1.2839E-02 | 1.5222E-03 | 5.5266E-04 | 0 |
| 7 | 6.1413 | -1.4677E-02 | -4.4073E-03 | -3.6209E-02 | 3.447E-02 | -1.406E-02 | 2.0083E-03 | 0 |
| 9 | -21.585 | -1.2106E-01 | 1.4069E-01 | -2.948E-01 | 2.7479E-01 | -1.1531E-01 | 1.8422E-02 | -1.8143E-04 |
| 10 | 53.179 | -1.9796E-01 | 3.8746E-01 | -5.8217E-01 | 4.5893E-01 | -1.9324E-01 | 4.0754E-02 | -3.3415E-03 |
| 11 | 9.318 | -1.5561E-01 | 4.9051E-01 | -5.841E-01 | 3.584E-01 | -1.0319E-01 | 2.6068E-03 | 5.1856E-03 |
| 12 | -1.255 | 5.3287E-02 | -6.8722E-02 | 5.5383E-02 | -1.4582E-02 | -4.7595E-03 | 3.1772E-03 | -4.3668E-04 |
| 13 | 1.0481 | 1.3206E-01 | -2.541E-01 | 2.1011E-01 | -1.1951E-01 | 4.5361E-02 | -1.1179E-02 | 1.6142E-03 |
| 14 | -7.0282 | 4.4391E-02 | -8.1188E-02 | 4.2486E-02 | -1.4166E-02 | 2.894E-03 | -3.1525E-04 | 1.3864E-05 |
| 15 | -7.3562 | -1.1543E-01 | 8.8375E-03 | 9.1538E-03 | -4.1888E-03 | 1.1135E-03 | -2.0406E-04 | 2.3929E-05 |
| 16 | -4.2432 | -1.0129E-01 | 3.6284E-02 | -9.2684E-03 | 1.4209E-03 | -4.8093E-05 | -2.1882E-05 | 3.7291E-06 |
| 17 | 71.682 | -7.6798E-02 | 8.7437E-02 | -4.5233E-02 | 1.2945E-02 | -2.2408E-03 | 2.4098E-04 | -1.5767E-05 |
| 18 | 23.726 | -4.7548E-02 | 5.1083E-02 | -2.2499E-02 | 5.3539E-03 | -7.7208E-04 | 6.9982E-05 | -3.9169E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | -9.9119E-07 | 0 |
| 10 | 0 | 0 |
| 11 | -8.1201E-04 | 0 |
| 12 | 0 | 0 |
| 13 | -1.0128E-04 | 0 |
| 14 | 0 | 0 |
| 15 | -1.5731E-06 | 4.368E-08 |
| 16 | -2.4045E-07 | 5.7038E-09 |
| 17 | 5.7561E-07 | -9.0015E-09 |
| 18 | 1.2409E-07 | -1.7055E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.16 | mm | 0.0653 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.28 | mm | 0.114 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.18 | mm | 0.0574 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.7 | mm | 0.15 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.56 | mm | 0.0445 | printed | TABLE-US-00025 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -22.67 | mm | 0.181 | printed | TABLE-US-00025 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -10.03 | mm | 0.0802 | printed | TABLE-US-00025 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -409.57 | mm | 3.28 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
