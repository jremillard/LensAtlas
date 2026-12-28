# Miniature camera lens, 6 elements, 4.42 mm, f/2

- lens: US9195030B2/embodiment-1
- source: US9195030B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.42 mm at f/2, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.367 | air | stop |
| 2 | 1.817 | 0.429 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.236 | 0.232 | air | asphere |
| 4 | 2.147 | 0.39 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.512 | 0.15 | air | asphere |
| 6 | -63.436 | 0.378 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.905 | 0.142 | air | asphere |
| 8 | -1.633 | 0.832 | 1.65 / 21.4 | element 4, asphere |
| 9 | -4.852 | 0.198 | air | asphere |
| 10 | 2.076 | 0.592 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.024 | 0.865 | air | asphere |
| 12 | 7.771 | 0.522 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.917 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.75067 | -2.4523E-02 | -3.1171E-02 | 1.3719E-01 | -2.4171E-01 | 1.9045E-01 | -5.921E-02 | 0 |
| 3 | 1.5034 | -8.3677E-02 | 2.0068E-02 | 1.6785E-02 | -8.0961E-02 | 7.9897E-02 | -3.9E-02 | 0 |
| 4 | -6.8711 | -1.9832E-02 | -3.7169E-02 | -7.9339E-02 | 1.4081E-01 | -1.516E-01 | 5.0291E-02 | 0 |
| 5 | -21.669 | -4.9049E-02 | -1.7929E-01 | 1.6379E-01 | -2.2352E-01 | 2.0092E-01 | -5.7173E-02 | 0 |
| 6 | -50 | -6.233E-02 | -7.3987E-02 | -1.2189E-01 | 1.874E-01 | -2.0524E-02 | -2.3335E-02 | 0 |
| 7 | -7.7624 | -3.5123E-02 | -6.7515E-02 | -5.4575E-03 | 1.316E-01 | -1.1427E-01 | 3.1067E-02 | 0 |
| 8 | -0.71219 | 6.8397E-02 | -1.0874E-01 | 1.7993E-01 | -1.477E-01 | 6.609E-02 | -1.2411E-02 | 0 |
| 9 | 3.3014 | -8.2582E-02 | 1.1206E-01 | -7.5939E-02 | 4.0333E-02 | -1.1646E-02 | 1.2966E-03 | 0 |
| 10 | -10.927 | 5.9095E-03 | -1.8138E-02 | 8.9963E-03 | -2.2898E-03 | 1.6464E-04 | 2.891E-05 | -5.0633E-06 |
| 11 | -6.5741 | 2.3111E-02 | -2.6683E-02 | 1.2019E-02 | -3.0187E-03 | 4.1385E-04 | -2.7995E-05 | 6.8502E-07 |
| 12 | -20.538 | -1.4548E-01 | 7.297E-02 | -2.6554E-02 | 6.2848E-03 | -8.565E-04 | 6.1408E-05 | -1.8165E-06 |
| 13 | -7.2425 | -7.3396E-02 | 3.2435E-02 | -1.0178E-02 | 2.036E-03 | -2.5332E-04 | 1.7448E-05 | -4.992E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.09 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.11 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.22 | mm | 0.0338 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
