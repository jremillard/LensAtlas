# Miniature camera lens, 4 elements, 4.53 mm, f/2.1

- lens: US8508863B2/embodiment-5
- source: US8508863B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 2.1
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.53 mm at f/2.1, with a half field of 36.3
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.066 | air | stop |
| 2 | 7.5209 | 1.318 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.6401 | 0.654 | air | asphere |
| 4 | -3.4001 | 0.464 | 1.633 / 23.4 | element 2, asphere |
| 5 | -24.948 | 0.448 | air | asphere |
| 6 | -3.5201 | 1.364 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.29489 | 0.165 | air | asphere |
| 8 | 1.29544 | 0.458 | 1.633 / 23.4 | element 4, asphere |
| 9 | 0.80659 | 1.4 | air | asphere |
| 10 | infinity | 0.7 | 1.516 / 64.1 |  |
| 11 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.65421E-02 | -5.50289E-03 | 1.31926E-03 | -1.82771E-03 | 5.58968E-06 | 0 | 0 |
| 3 | 2.95947 | -1.94576E-02 | -5.09766E-03 | 4.19793E-03 | -8.63245E-04 | 3.65548E-05 | 0 | 0 |
| 4 | -0.368387 | -7.41305E-02 | 9.58616E-03 | 5.30607E-03 | -8.3904E-04 | -8.71621E-06 | 0 | 0 |
| 5 | -1 | -4.15062E-02 | 1.18259E-02 | -1.23706E-03 | -1.40272E-04 | 3.65047E-05 | 0 | 0 |
| 6 | -1.47153 | 4.51132E-02 | -4.95874E-02 | 3.4097E-02 | -1.56743E-02 | 4.33836E-03 | -6.55428E-04 | 4.16042E-05 |
| 7 | -2.96373 | -2.80401E-02 | 9.83752E-04 | 4.94203E-04 | -1.06076E-04 | -9.91701E-07 | 2.22915E-06 | 0 |
| 8 | -3.35428 | -1.17165E-02 | 2.26173E-04 | 1.27366E-04 | -1.62719E-06 | -8.99993E-06 | 1.59851E-06 | -9.12823E-08 |
| 9 | -2.79229 | -1.55523E-02 | 1.53297E-03 | 8.88517E-05 | -7.82841E-05 | 1.30724E-05 | -1.00108E-06 | 2.89348E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
