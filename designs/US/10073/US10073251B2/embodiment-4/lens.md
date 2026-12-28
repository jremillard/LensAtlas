# Miniature camera lens, 6 elements, 4.51 mm, f/2.2

- lens: US10073251B2/embodiment-4
- source: US10073251B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 2.2
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.51 mm at f/2.2, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.749 | 0.91 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.752 | 0.038 | air | asphere |
| 3 | -6.702 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 4 | 99.951 | 0.352 | air | asphere |
| 5 | infinity | 0.419 | air | stop |
| 6 | -131.575 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 7 | 11.021 | 0.182 | air | asphere |
| 8 | -3.368 | 0.283 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.632 | 0.03 | air | asphere |
| 10 | 1.415 | 0.342 | 1.584 / 28.2 | element 5, asphere |
| 11 | 1.599 | 0.446 | air | asphere |
| 12 | -7.662 | 0.686 | 1.584 / 28.2 | element 6, asphere |
| 13 | 6.19 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3187 | -9.8001E-03 | 2.9608E-02 | -6.4149E-02 | 6.2208E-02 | -3.156E-02 | 5.6074E-03 | 0 |
| 2 | -36.955 | -5.5363E-03 | -5.3724E-03 | -2.3741E-03 | 5.6588E-03 | -4.0519E-03 | 9.3801E-04 | 0 |
| 3 | -11.693 | 4.4089E-02 | -2.2122E-02 | 8.1203E-03 | 5.2103E-03 | -2.5733E-03 | 6.4582E-04 | 0 |
| 4 | -90 | 5.1098E-02 | -3.9855E-02 | 2.5319E-02 | -6.7212E-03 | 2.141E-04 | 0 | 0 |
| 6 | -16.805 | -1.2752E-01 | -6.6368E-02 | 9.4965E-02 | -4.0936E-02 | 1.668E-02 | 0 | 0 |
| 7 | 19.417 | -5.8507E-02 | -1.3631E-01 | 6.6818E-03 | 4.7638E-02 | 4.8764E-03 | 0 | 0 |
| 8 | -52.306 | 2.3102E-01 | -2.3326E-01 | 3.1077E-02 | 6.8065E-03 | -7.6064E-03 | 0 | 0 |
| 9 | -14.384 | 2.507E-03 | 1.5615E-01 | -1.8698E-01 | 8.5047E-02 | -1.6536E-02 | 8.7436E-04 | 0 |
| 10 | -0.87006 | -4.0754E-01 | 3.1038E-01 | -4.3012E-01 | 3.6413E-01 | -1.5432E-01 | 3.1866E-02 | -2.574E-03 |
| 11 | -0.71102 | -1.4911E-01 | -5.1824E-02 | 8.3347E-02 | -4.1361E-02 | 9.4553E-03 | -9.9585E-04 | 3.9086E-05 |
| 12 | 4.4524 | -1.2314E-01 | 1.5601E-01 | -7.6144E-02 | 1.9437E-02 | -2.7945E-03 | 2.1849E-04 | -7.3264E-06 |
| 13 | -1.3381 | -1.4648E-01 | 8.4091E-02 | -3.9037E-02 | 1.2234E-02 | -2.2638E-03 | 2.1913E-04 | -8.4861E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.51 | mm | 0.0761 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.4 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -122.46 | mm | 0.98 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.51 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.75 | mm | 0.046 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
