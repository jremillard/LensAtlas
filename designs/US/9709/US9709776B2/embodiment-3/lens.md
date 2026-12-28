# Camera lens, 6 elements, 10.64 mm, f/2.9

- lens: US9709776B2/embodiment-3
- source: US9709776B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.64
- f_number: 2.9
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 10.64 mm at f/2.9, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.667 | air | stop |
| 2 | 2.741 | 1.639 | 1.544 / 55.9 | element 1, asphere |
| 3 | 21.578 | 0.239 | air | asphere |
| 4 | 20.669 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.624 | 0.706 | air | asphere |
| 6 | -76.923 | 0.412 | 1.639 / 23.5 | element 3, asphere |
| 7 | 22.046 | 0.134 | air | asphere |
| 8 | 13.247 | 2.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 25.73 | 1.216 | air | asphere |
| 10 | 19.706 | 0.694 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.725 | 0.202 | air | asphere |
| 12 | 25.794 | 1.764 | 1.639 / 23.5 | element 6, asphere |
| 13 | -88.339 | 0.493 | air | asphere |
| 14 | infinity | 0.345 | 1.517 / 64.2 |  |
| 15 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.05895 | 1.589E-03 | -2.2361E-04 | 4.3334E-04 | -1.2374E-04 | 2.2772E-05 | 0 | 0 |
| 3 | 90 | -5.2939E-03 | -5.8308E-04 | 6.3359E-03 | -3.7756E-03 | 1.0139E-03 | -1.0486E-04 | 0 |
| 4 | 89.799 | -2.3016E-02 | 1.6315E-02 | 3.7605E-03 | -6.353E-03 | 2.0591E-03 | -2.4501E-04 | 0 |
| 5 | -1.4641 | -9.9006E-03 | 2.2302E-02 | -2.3288E-03 | -1.4855E-03 | 2.6942E-04 | 0 | 0 |
| 6 | 90 | -2.3023E-03 | 5.529E-03 | 4.0094E-03 | -2.6329E-03 | 6.3474E-04 | -6.6888E-05 | 0 |
| 7 | 66.519 | 3.0937E-04 | 4.9138E-03 | 2.1381E-03 | -1.3898E-03 | 3.5156E-04 | -3.9688E-05 | 0 |
| 8 | 25.817 | 6.5712E-04 | 7.211E-04 | 7.8495E-05 | 0 | 0 | 0 | 0 |
| 9 | -8.427 | -2.5994E-04 | 2.1448E-04 | -4.2925E-05 | 0 | 0 | 0 | 0 |
| 10 | 29.378 | -3.2851E-02 | -3.6064E-03 | 2.462E-03 | -4.0408E-04 | 1.3844E-05 | 2.6644E-06 | -1.891E-07 |
| 11 | -0.40266 | -4.0133E-02 | 3.2E-03 | 9.5742E-04 | -3.1231E-04 | 3.7562E-05 | -2.1371E-06 | 4.8404E-08 |
| 12 | 58.552 | -1.8095E-02 | 7.6026E-03 | -1.5094E-03 | 1.5869E-04 | -9.8999E-06 | 3.5226E-07 | -6.437E-09 |
| 13 | -90 | -2.0123E-02 | 6.2807E-03 | -1.0107E-03 | 9.1568E-05 | -4.9274E-06 | 1.4504E-07 | -1.8303E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.64 | mm | 0.0426 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.17 | mm | 0.0974 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.77 | mm | 0.214 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 47.25 | mm | 0.378 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 31.43 | mm | 0.251 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
