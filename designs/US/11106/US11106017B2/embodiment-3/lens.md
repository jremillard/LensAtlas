# Miniature camera lens, 6 elements, 3.606 mm, f/2

- lens: US11106017B2/embodiment-3
- source: US11106017B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.606
- f_number: 2
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of -+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.606 mm at f/2, with a half field of 38.85 degrees.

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
- Half field: 38.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.738 | 0.222 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.199 | 0.045 | air | 2 in the patent, asphere |
| 4 | 1.427 | 0.532 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 11.687 | 0.143 | air | 4 in the patent, asphere |
| 6 | 2.253 | 0.294 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 3.968 | 0.521 | air | 6 in the patent, asphere |
| 8 | -3.656 | 0.349 | 1.8044 / 39.59 | 7 in the patent, element 4, asphere |
| 9 | -2.426 | 0.399 | air | 8 in the patent, asphere |
| 10 | -0.852 | 0.243 | 1.6355 / 23.97 | 9 in the patent, element 5, asphere |
| 11 | -1.027 | 0.03 | air | 10 in the patent, asphere |
| 12 | 3.035 | 0.871 | 1.804 / 46.57 | 11 in the patent, element 6, asphere |
| 13 | 1.707 | 0.741 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7576 | -1.2865E-01 | 7.6348E-02 | -6.9312E-02 | -2.862E-02 | 4.0782E-03 | 1.2041E-01 | -8.3094E-02 |
| 3 | -2.9 | -1.4679E-01 | 2.137E-01 | -2.0752E-01 | -1.9366E-01 | 2.7683E-01 | 2.9198E-01 | -3.247E-01 |
| 4 | 0.60243 | -2.1964E-01 | 1.7826E-01 | -1.3804E-01 | -2.0315E-01 | 1.1928E-01 | 3.6941E-01 | -2.7784E-01 |
| 5 | -100 | -1.8686E-01 | 1.4546E-01 | -1.1474E-01 | 8.6955E-02 | 4.4418E-03 | -1.4492E-01 | 1.648E-01 |
| 6 | -1.6664 | -1.6898E-01 | 1.2311E-02 | -7.8501E-03 | 3.4448E-02 | 3.6165E-02 | -7.0884E-02 | 4.3265E-02 |
| 7 | 2.8056 | -5.8263E-02 | -1.0542E-01 | -3.5947E-02 | 1.3861E-01 | -8.4152E-02 | -7.7543E-02 | 6.5208E-02 |
| 8 | 0 | -1.1726E-01 | -6.2015E-03 | -7.8073E-02 | -1.6659E-02 | 1.5551E-02 | -3.6127E-02 | 3.9927E-02 |
| 9 | 3.2516 | -9.8627E-02 | 1.8597E-02 | 1.6482E-02 | -2.897E-02 | -2.2877E-03 | 5.9681E-03 | 1.6754E-02 |
| 10 | -3.1456 | -1.31E-01 | 3.7138E-02 | -3.6524E-02 | -2.6586E-03 | 1.3484E-02 | -1.6396E-03 | -1.0093E-03 |
| 11 | -3.1318 | 1.4942E-02 | -2.8732E-02 | 6.9771E-03 | 1.3729E-03 | 7.2587E-04 | 2.2169E-04 | -1.9366E-04 |
| 12 | -17.471 | -9.5062E-02 | 1.7023E-02 | -2.1935E-04 | 1.0297E-05 | -1.6384E-05 | -2.0362E-05 | 3.8241E-06 |
| 13 | -9.9764 | -4.336E-02 | 8.4111E-03 | -1.4353E-03 | 1.2453E-04 | -2.8967E-06 | -4.2879E-07 | 1.3905E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.606 | mm | 0.0144 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
