# Miniature camera lens, 6 elements, 3.39 mm, f/1.95

- lens: US10627602B2/embodiment-3
- source: US10627602B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 1.95
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 3.39 mm at f/1.95, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.904 | 0.48 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.537 | 0.038 | air | asphere |
| 3 | infinity | 0.021 | air | stop |
| 4 | 2.824 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.345 | 0.35 | air | asphere |
| 6 | 18.822 | 0.616 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.491 | 0.281 | air | asphere |
| 8 | -0.906 | 0.318 | 1.639 / 23.3 | element 4, asphere |
| 9 | -1.05 | 0.05 | air | asphere |
| 10 | 4.586 | 0.711 | 1.544 / 55.9 | element 5, asphere |
| 11 | -7.788 | 0.187 | air | asphere |
| 12 | 2.51 | 0.453 | 1.65 / 21.5 | element 6, asphere |
| 13 | 1.213 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.59405 | -8.784E-03 | 8.7618E-02 | -2.2083E-01 | 2.5856E-01 | -1.4894E-01 | 1.2389E-02 | 0 |
| 2 | -82.696 | -1.5943E-01 | 5.2229E-01 | -1.2915E+00 | 1.9777E+00 | -1.785E+00 | 6.6414E-01 | 0 |
| 4 | -90 | 1.7719E-01 | -9.3398E-01 | 3.0303E+00 | -5.5185E+00 | 5.1752E+00 | -1.9611E+00 | 0 |
| 5 | -6.0742 | -4.5544E-02 | 1.1266E-01 | 8.6112E-02 | -4.07E-01 | 4.487E-01 | -1.6808E-01 | 0 |
| 6 | 90 | -7.9848E-02 | -5.7484E-02 | 1.3952E-01 | -2.373E-01 | 1.0687E-01 | 0 | 0 |
| 7 | -7.6827 | -8.8381E-02 | -6.5143E-03 | -6.6283E-02 | 7.2578E-02 | -2.8827E-02 | 1.5074E-03 | 0 |
| 8 | -2.4797 | -6.2331E-02 | 7.8718E-02 | -2.0561E-01 | 3.4933E-01 | -2.2659E-01 | 5.8236E-02 | -4.3847E-03 |
| 9 | -2.4082 | 4.6551E-02 | -1.4347E-01 | 1.2639E-01 | -1.7075E-02 | -1.2671E-02 | 4.2063E-03 | -3.1221E-04 |
| 10 | -11.964 | 1.3046E-01 | -1.6585E-01 | 1.0494E-01 | -4.4768E-02 | 1.1189E-02 | -1.4267E-03 | 7.1401E-05 |
| 11 | -1.4435 | 2.237E-01 | -1.5749E-01 | 5.6524E-02 | -1.2564E-02 | 1.6312E-03 | -1.1165E-04 | 3.081E-06 |
| 12 | -5.5383 | -2.4168E-02 | -6.9285E-02 | 4.2372E-02 | -1.1853E-02 | 1.8191E-03 | -1.4585E-04 | 4.701E-06 |
| 13 | -4.226 | -6.1336E-02 | 6.1296E-04 | 3.9786E-03 | -1.1202E-03 | 1.4963E-04 | -9.9997E-06 | 2.6132E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.19 | mm | 0.21 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.73 | mm | 0.0538 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -73.52 | mm | 0.588 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.19 | mm | 0.0335 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -74.3595): strongly curved meniscus of weak power,
  printed -73.52 (about 1% off) is within its sensitivity to rounding.
