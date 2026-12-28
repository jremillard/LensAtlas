# Miniature camera lens, 7 elements, 5.58 mm, f/1.68

- lens: US11106011B2/embodiment-6
- source: US11106011B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 1.68
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.58 mm at f/1.68, with a half field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.922 | 0.98 | 1.545 / 56 | element 1, asphere |
| 2 | 11.449 | 0.125 | air | asphere |
| 3 | -11.473 | 0.269 | 1.66 / 20.4 | element 2, asphere |
| 4 | -25.41 | 0.389 | air | asphere |
| 5 | infinity | -0.257 | air | stop |
| 6 | 13.917 | 0.474 | 1.535 / 56.3 | element 3, asphere |
| 7 | -10.434 | 0.075 | air | asphere |
| 8 | 33.477 | 0.496 | 1.669 / 19.4 | element 4, asphere |
| 9 | 3.875 | 0.49 | air | asphere |
| 10 | 8.11 | 0.269 | 1.65 / 21.5 | element 5, asphere |
| 11 | 15.731 | 0.284 | air | asphere |
| 12 | -5.607 | 0.542 | 1.559 / 40.4 | element 6, asphere |
| 13 | 2.946 | 0.05 | air | asphere |
| 14 | 2.494 | 0.73 | 1.66 / 20.4 | element 7, asphere |
| 15 | 5.287 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1644 | 1.3997E-02 | 9.1327E-04 | 5.7735E-04 | -2.4117E-04 | -5.1428E-05 | 0 | 0 |
| 2 | -14.19 | 7.7025E-02 | -5.618E-02 | 1.9924E-02 | -3.5089E-03 | 2.0688E-04 | 0 | 0 |
| 3 | -6.2685 | 2.4738E-01 | -2.0274E-01 | 9.5977E-02 | -2.2216E-02 | 2.0711E-03 | 0 | 0 |
| 4 | 5.3195 | 3.1288E-01 | -1.9493E-01 | 1.2311E-02 | 4.7786E-02 | -1.5039E-02 | 0 | 0 |
| 6 | -90 | 1.6856E-01 | -4.4196E-02 | -8.3438E-02 | 7.5623E-02 | -1.4962E-02 | -1.129E-03 | 0 |
| 7 | -90 | 5.8463E-02 | 2.9579E-03 | -5.5966E-02 | 4.1198E-02 | -9.2148E-03 | 0 | 0 |
| 8 | 90 | 6.9751E-03 | -6.9114E-03 | -4.4441E-03 | -1.1247E-03 | 1.3786E-03 | 0 | 0 |
| 9 | -27.299 | -4.978E-03 | -2.7929E-03 | -6.3363E-03 | -1.4249E-03 | -3.7576E-05 | 0 | 0 |
| 10 | 4.8201 | -1.7446E-01 | 1.2764E-01 | -2.756E-01 | 2.227E-01 | -2.0121E-02 | -9.4253E-02 | 4.0442E-02 |
| 11 | 88.459 | -1.7104E-01 | 1.0774E-01 | -2.7204E-01 | 3.9865E-01 | -3.0043E-01 | 1.101E-01 | -1.4978E-02 |
| 12 | 14.137 | -5.9357E-02 | -3.6053E-02 | -2.9399E-02 | 1.207E-01 | -8.5316E-02 | 1.8429E-02 | 0 |
| 13 | -90 | -1.1486E-01 | 6.9733E-02 | -2.7229E-02 | 2.4416E-03 | 8.2074E-04 | -1.5222E-04 | 0 |
| 14 | -49.67 | -1.4022E-01 | 6.1976E-02 | 7.021E-03 | -2.8956E-02 | 1.5123E-02 | -3.261E-03 | 2.581E-04 |
| 15 | 4.4507 | -1.2411E-01 | 5.5261E-02 | -2.2568E-02 | 6.1142E-03 | -1.0618E-03 | 1.1718E-04 | -6.8879E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -31.94 | mm | 0.256 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.23 | mm | 0.0898 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.38 | mm | 0.203 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.48 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
