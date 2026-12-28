# Miniature camera lens, 8 elements, 4.96 mm, f/1.39

- lens: US10571661B2/embodiment-13
- source: US10571661B2
- example: Embodiment 13, TABLE-US-00060 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.96
- f_number: 1.39
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 4.96 mm at f/1.39, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.547 | air | stop |
| 2 | 2.446 | 0.897 | 1.535 / 55.8 | element 1, asphere |
| 3 | 4.691 | 0.072 | air | asphere |
| 4 | 3.395 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.597 | 0.214 | air | asphere |
| 6 | 2.855 | 0.535 | 1.544 / 56 | element 3, asphere |
| 7 | 7.53 | 0.057 | air | asphere |
| 8 | infinity | 0.418 | air |  |
| 9 | -115.559 | 0.372 | 1.66 / 20.4 | element 4, asphere |
| 10 | 13.126 | 0.134 | air | asphere |
| 11 | -5.593 | 0.581 | 1.544 / 56 | element 5, asphere |
| 12 | -2.14 | 0.056 | air | asphere |
| 13 | 5.706 | 0.484 | 1.639 / 23.5 | element 6, asphere |
| 14 | 4.597 | 0.651 | air | asphere |
| 15 | 3.036 | 0.425 | 1.535 / 55.8 | element 7, asphere |
| 16 | 1.658 | 0.328 | air | asphere |
| 17 | -24.87 | 0.5 | 1.535 / 55.8 | element 8, asphere |
| 18 | -299.471 | 0.25 | air | asphere |
| 19 | infinity | 0.19 | 1.517 / 64.2 |  |
| 20 | infinity | 0.148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10945 | 1.4287E-03 | -2.8614E-03 | -6.6898E-04 | 1.2461E-03 | -7.7013E-04 | 1.0669E-04 | 0 |
| 3 | -1.0561 | -1.0312E-02 | -3.9103E-02 | 2.2185E-02 | -5.3361E-03 | 4.6294E-04 | 0 | 0 |
| 4 | -33.831 | 3.4384E-02 | -9.9611E-02 | 8.3065E-02 | -3.2881E-02 | 7.0643E-03 | -6.405E-04 | 0 |
| 5 | -11.974 | 3.2438E-03 | -2.5075E-02 | 2.5946E-02 | -5.2001E-03 | -1.3625E-03 | 5.6365E-04 | 0 |
| 6 | -7.6708 | 1.1063E-02 | -7.4225E-03 | -3.3831E-03 | 4.3835E-03 | -2.4311E-03 | 5.1549E-04 | 0 |
| 7 | 9.4532 | -1.3664E-02 | 3.6719E-03 | -1.4047E-02 | 8.4231E-03 | -3.0067E-03 | 4.2951E-04 | 0 |
| 9 | -90 | -8.1596E-02 | 3.6332E-02 | -5.698E-02 | 4.0396E-02 | -1.0501E-02 | -3.5338E-04 | 3.8684E-04 |
| 10 | 51.885 | -1.531E-01 | 2.5493E-01 | -3.2282E-01 | 2.1508E-01 | -7.6516E-02 | 1.3636E-02 | -9.459E-04 |
| 11 | 9.3261 | -1.2662E-01 | 4.1664E-01 | -5.3134E-01 | 3.7202E-01 | -1.5372E-01 | 3.7755E-02 | -5.2127E-03 |
| 12 | -1.1112 | 7.2869E-02 | -6.5701E-02 | 3.6398E-02 | -1.1207E-02 | 1.4547E-03 | 7.8266E-05 | -2.7057E-05 |
| 13 | 1.4104 | 1.0282E-01 | -1.6673E-01 | 1.1659E-01 | -5.5997E-02 | 1.7962E-02 | -3.7406E-03 | 4.5628E-04 |
| 14 | -5.4455 | 3.4953E-02 | -5.3413E-02 | 2.3595E-02 | -6.6379E-03 | 1.1459E-03 | -1.0549E-04 | 3.9184E-06 |
| 15 | -9.2287 | -1.3299E-01 | 5.533E-02 | -3.0776E-02 | 1.3296E-02 | -3.4432E-03 | 5.3473E-04 | -4.9282E-05 |
| 16 | -4.5896 | -9.5422E-02 | 4.3221E-02 | -1.8071E-02 | 5.3414E-03 | -9.9563E-04 | 1.1505E-04 | -8.0684E-06 |
| 17 | -90 | -1.2459E-02 | 8.6885E-03 | -3.6215E-03 | 8.2781E-04 | -1.0822E-04 | 8.2471E-06 | -3.5809E-07 |
| 18 | 58.557 | 3.1037E-03 | -5.6622E-03 | 3.0212E-03 | -8.7741E-04 | 1.4427E-04 | -1.3809E-05 | 7.6308E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.0182E-06 | 0 |
| 11 | 3.2041E-04 | 0 |
| 12 | 0 | 0 |
| 13 | -2.4215E-05 | 0 |
| 14 | 0 | 0 |
| 15 | 2.4899E-06 | -5.3142E-08 |
| 16 | 3.1694E-07 | -5.3772E-09 |
| 17 | 8.1113E-09 | -7.3741E-11 |
| 18 | -2.2572E-08 | 2.7652E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.96 | mm | 0.0198 | printed | TABLE-US-00060 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.39 | mm | 0.0671 | printed | TABLE-US-00060 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.6 | mm | 0.149 | printed | TABLE-US-00060 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.12 | mm | 0.065 | printed | TABLE-US-00060 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.84 | mm | 0.143 | printed | TABLE-US-00060 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00060 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -44.62 | mm | 0.357 | printed | TABLE-US-00060 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00060 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -50.73 | mm | 0.406 | printed | TABLE-US-00060 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
