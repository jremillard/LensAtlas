# Miniature camera lens, 6 elements, 3.43 mm, f/2.41

- lens: US12717117B2/embodiment-8
- source: US12717117B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.41
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.43 mm at f/2.41, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5974 | 0.2 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.7459 | 0.869 | air | asphere |
| 3 | infinity | -0.032 | air | stop |
| 4 | 11.5329 | 0.862 | 1.544 / 56 | element 2, asphere |
| 5 | -2.3048 | 0.1 | air | asphere |
| 6 | infinity | 4.2 | 1.803 / 46.8 |  |
| 7 | infinity | 0.45 | air |  |
| 8 | 5.9971 | 0.26 | 1.686 / 18.4 | element 3, asphere |
| 9 | 2.2047 | 0.11 | air | asphere |
| 10 | 2.9424 | 1.691 | 1.544 / 56 | element 4, asphere |
| 11 | -39.9835 | 0.108 | air | asphere |
| 12 | infinity | 0.992 | air |  |
| 13 | 3.3224 | 1.703 | 1.544 / 56 | element 5, asphere |
| 14 | -2.8481 | 0.15 | air | asphere |
| 15 | 1.7341 | 0.43 | 1.544 / 56 | element 6, asphere |
| 16 | 0.9235 | 0.957 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 89.7485 | 4.503989E-03 | -3.2306454E-02 | 1.0583143E-02 | 1.2575288E-02 | -1.8091539E-02 | 9.1450746E-03 | -1.7168051E-03 |
| 2 | -4.77219 | 1.3495494E-01 | -4.6906433E-02 | -7.9897628E-02 | 2.4679526E-01 | -2.8907687E-01 | 1.702256E-01 | -3.9736293E-02 |
| 4 | 60.726 | -1.8201814E-03 | 3.0930461E-02 | -1.4296889E-01 | 3.7260584E-01 | -5.3662495E-01 | 4.0584795E-01 | -1.2466622E-01 |
| 5 | -0.940128 | -1.3140712E-02 | -2.971762E-03 | 9.239382E-03 | -1.9826974E-02 | 2.1440946E-02 | -1.0901236E-02 | 2.373899E-03 |
| 8 | -90 | -4.9374239E-02 | 8.9067248E-02 | -7.3072334E-02 | 1.9329144E-02 | 1.3671452E-02 | -1.5475707E-02 | 7.16929E-03 |
| 9 | -7.55487 | -7.0874265E-02 | 1.5423997E-01 | -1.6163815E-01 | 1.0308075E-01 | -4.3236507E-02 | 1.2209165E-02 | -2.3036738E-03 |
| 10 | -10.0351 | 1.033283E-02 | 2.6824235E-03 | -1.2639835E-02 | 1.0788169E-02 | -4.8092918E-03 | 1.3036299E-03 | -2.234243E-04 |
| 11 | -90 | 2.3071967E-02 | -4.4095999E-02 | 2.3097884E-02 | -7.3839159E-03 | 1.5573376E-03 | -2.0889896E-04 | 1.5916031E-05 |
| 13 | -11.3864 | 6.7437602E-02 | -3.7109681E-02 | 1.4944683E-02 | -5.0994306E-03 | 1.2349793E-03 | -1.8988765E-04 | 1.7641787E-05 |
| 14 | -6.31926 | 5.4832792E-02 | -2.1088531E-02 | 2.8305062E-03 | -2.7333022E-04 | 2.1338881E-04 | -8.7622086E-05 | 1.7959069E-05 |
| 15 | -1.3962 | -1.2566706E-01 | 3.1840275E-02 | -1.0257804E-02 | 3.9326353E-03 | -9.8867472E-04 | 1.4683487E-04 | -1.2579147E-05 |
| 16 | -1.78236 | -1.2298843E-01 | 4.2350754E-02 | -1.3546591E-02 | 3.5350551E-03 | -6.0762633E-04 | 6.3241082E-05 | -3.6393578E-06 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 8 | -1.9328606E-03 | 3.1454439E-04 | -2.8777868E-05 | 1.1413424E-06 |
| 9 | 2.788863E-04 | -1.961353E-05 | 6.0980843E-07 | 0 |
| 10 | 2.3796652E-05 | -1.44431E-06 | 3.8299725E-08 | 0 |
| 11 | -5.1234466E-07 | -1.2679598E-10 | 0 | 0 |
| 13 | -9.0825763E-07 | 1.9914894E-08 | 0 | 0 |
| 14 | -2.0161618E-06 | 1.1778101E-07 | -2.790534E-09 | 0 |
| 15 | 5.6666183E-07 | -9.4162589E-09 | -6.2209496E-11 | 0 |
| 16 | 8.9063687E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.11 | mm | 0.0409 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.47 | mm | 0.0358 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
