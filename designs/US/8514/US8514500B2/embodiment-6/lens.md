# Miniature camera lens, 5 elements, 4.2 mm, f/2.75

- lens: US8514500B2/embodiment-6
- source: US8514500B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.75
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.2 mm at f/2.75, with a half field of 33.9
degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45465 | 0.509 | 1.544 / 55.9 | element 1, asphere |
| 2 | 15.9313 | -0.007 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | 8.3316 | 0.25 | 1.607 / 26.6 | element 2, asphere |
| 5 | 3.1093 | 0.856 | air | asphere |
| 6 | -0.66087 | 0.286 | 1.607 / 26.6 | element 3, asphere |
| 7 | -0.77666 | 0.05 | air | asphere |
| 8 | 1.77814 | 0.462 | 1.607 / 26.6 | element 4, asphere |
| 9 | 1.19587 | 0.21 | air | asphere |
| 10 | 4.345 | 1.075 | 1.544 / 55.9 | element 5, asphere |
| 11 | -16.6113 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.01313 | 1.35557E-02 | -4.72198E-02 | -1.31727E-02 | -1.51245E-01 | 9.52776E-02 | -1.83841E-01 | 1.26129E-01 |
| 2 | -30 | -1.98987E-01 | 5.28793E-02 | 3.85979E-02 | -9.80546E-02 | -4.00823E-02 | -4.2353E-02 | 1.4307E-01 |
| 4 | -30 | -9.66825E-02 | 2.16601E-01 | 7.43614E-02 | -1.10349E-01 | 6.54523E-02 | 8.43401E-02 | -2.18332E-02 |
| 5 | -13.4042 | 1.3133E-01 | 9.68137E-02 | 1.6608E-01 | -3.31201E-01 | 2.3955E-01 | 2.66093E-01 | -9.75437E-02 |
| 6 | -3.10013 | -5.28662E-01 | 4.07851E-01 | 2.53533E-02 | -1.4539E-01 | -2.39178E-01 | 5.65601E-01 | -5.05166E-01 |
| 7 | -1.90646 | -9.63617E-02 | -3.28896E-02 | 1.25193E-01 | 7.55696E-02 | -7.36015E-02 | -6.723E-02 | 4.88982E-02 |
| 8 | -19.3358 | -6.24137E-02 | 2.958E-02 | -1.20092E-02 | 8.95985E-04 | 3.28747E-04 | 0 | 0 |
| 9 | -8.49252 | -5.57215E-02 | 2.17003E-02 | -7.27913E-03 | 9.82452E-04 | 3.44888E-05 | -3.29302E-05 | 0 |
| 10 | -1 | -4.92804E-02 | 8.55641E-03 | -1.4611E-04 | -7.1511E-05 | -4.37824E-07 | -1.54849E-05 | 0 |
| 11 | -1 | -1.2562E-02 | -2.90219E-03 | 6.33877E-04 | 8.73589E-06 | -6.90706E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -109.35 | mm | 0.875 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.59 | mm | 0.0687 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
