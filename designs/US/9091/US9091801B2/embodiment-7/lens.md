# Miniature camera lens, 5 elements, 3.69 mm, f/2.1

- lens: US9091801B2/embodiment-7
- source: US9091801B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.1
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.69 mm at f/2.1, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.315 | air | stop |
| 2 | 1.406 | 0.501 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.551 | 0.044 | air | asphere |
| 4 | 2.101 | 0.221 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.224 | 0.566 | air | asphere |
| 6 | -4.571 | 0.383 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.919 | 0.388 | air | asphere |
| 8 | 10.681 | 0.371 | 1.614 / 25.6 | element 4, asphere |
| 9 | 22.835 | 0.155 | air | asphere |
| 10 | 1.898 | 0.833 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.37 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.011808 | -5.304E-03 | 9.8291E-02 | -2.3559E-01 | 3.2649E-01 | -2.0223E-01 | 4.4892E-02 | -4.0312E-03 |
| 3 | -30 | -1.1239E-01 | -1.1021E-01 | 7.9431E-01 | -1.3843E+00 | 1.2269E+00 | -4.8639E-01 | 0 |
| 4 | -9.6348 | -2.4428E-01 | 4.8227E-02 | 7.0174E-01 | -1.178E+00 | 9.5289E-01 | -3.7004E-01 | 0 |
| 5 | -1.8896 | -5.1256E-02 | 1.4105E-02 | 3.1081E-01 | -7.6925E-02 | -3.1981E-01 | 3.6031E-01 | 0 |
| 6 | 5 | -1.4147E-01 | -1.679E-01 | -1.8729E-01 | 2.081E+00 | -5.0691E+00 | 5.2685E+00 | -1.9016E+00 |
| 7 | 8.1482 | -1.3621E-01 | -6.372E-02 | -5.5957E-01 | 1.9223E+00 | -2.661E+00 | 1.744E+00 | -4.2319E-01 |
| 8 | -30 | 2.7709E-01 | -5.7553E-01 | 5.6228E-01 | -3.9055E-01 | 1.5815E-01 | -3.0389E-02 | 1.7753E-03 |
| 9 | -30 | 1.3326E-01 | -1.7561E-01 | 9.0657E-02 | -3.8147E-02 | 1.2293E-02 | -2.1619E-03 | 1.4374E-04 |
| 10 | -2.5021 | -3.3494E-01 | 2.0193E-01 | -7.2025E-02 | 1.6717E-02 | -2.4307E-03 | 1.9969E-04 | -7.0615E-06 |
| 11 | -4.2431 | -1.4531E-01 | 8.4294E-02 | -3.84E-02 | 1.1323E-02 | -1.9636E-03 | 1.7944E-04 | -6.6223E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.86 | mm | 0.279 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -193.41 | mm | 1.55 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.3 | mm | 0.258 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.36 | mm | 0.163 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
