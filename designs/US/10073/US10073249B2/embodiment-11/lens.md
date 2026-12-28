# Miniature camera lens, 6 elements, 3.88 mm, f/2.3

- lens: US10073249B2/embodiment-11
- source: US10073249B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.3
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.88 mm at f/2.3, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.803 | 0.495 | 1.535 / 56.3 | element 1, asphere |
| 2 | -139.86 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.346 | 0.283 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.347 | 0.283 | air | asphere |
| 6 | 1.624 | 0.244 | 1.535 / 55.8 | element 3, asphere |
| 7 | 1.607 | 0.381 | air | asphere |
| 8 | 8.351 | 0.885 | 1.535 / 55.8 | element 4, asphere |
| 9 | -2.441 | 0.085 | air | asphere |
| 10 | -1.135 | 0.522 | 1.639 / 23.3 | element 5, asphere |
| 11 | -1.296 | 0.05 | air | asphere |
| 12 | 1.565 | 0.681 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.984 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.848 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.0897 | -3.0217E-03 | -5.6093E-03 | -2.9664E-04 | -5.2981E-04 | -1.0295E-03 | 0 | 0 |
| 2 | -30 | -4.7732E-02 | 5.1736E-03 | 1.9692E-03 | -9.9889E-03 | 3.0856E-03 | 0 | 0 |
| 4 | -5.7514 | -3.8831E-02 | -1.2E-02 | -2.899E-02 | 2.8473E-02 | -1.5751E-02 | 1.2217E-03 | 0 |
| 5 | 0.91138 | -1.2361E-01 | 2.3761E-02 | -3.671E-02 | 1.6205E-02 | 6.9332E-03 | -2.7924E-03 | 0 |
| 6 | -1.5011 | -1.6271E-01 | 2.2239E-02 | -3.3206E-02 | 3.7367E-02 | -1.0025E-02 | -2.2734E-04 | 0 |
| 7 | -3.4525 | -5.8742E-02 | -5.453E-02 | 1.4242E-02 | 2.228E-02 | -2.394E-02 | 5.9007E-03 | 0 |
| 8 | 17.476 | 4.5126E-04 | -3.303E-02 | 2.8137E-02 | -1.8807E-02 | -4.2174E-05 | 4.2958E-03 | -8.8203E-04 |
| 9 | 0.54796 | -2.468E-02 | -2.7055E-03 | 1.8676E-02 | -1.3857E-02 | 2.1783E-03 | 1.2403E-03 | 0 |
| 10 | -3.9688 | 1.9514E-02 | 6.4763E-03 | 2.6813E-02 | -3.8521E-02 | 1.9476E-02 | -3.9469E-03 | 1.7209E-04 |
| 11 | -3.383 | 1.9971E-02 | 6.1736E-02 | -4.0343E-02 | 1.6839E-02 | -4.2732E-03 | 4.3026E-04 | 1.2278E-06 |
| 12 | -1.4825 | -2.2097E-01 | 1.255E-01 | -6.1807E-02 | 2.143E-02 | -4.3671E-03 | 4.6971E-04 | -2.0727E-05 |
| 13 | -3.7596 | -7.6881E-02 | 3.6423E-02 | -1.4689E-02 | 3.9365E-03 | -6.5027E-04 | 5.9454E-05 | -2.2797E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.84 | mm | 0.111 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 75.42 | mm | 0.603 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 70.8 | mm | 0.566 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 54.04 | mm | 0.432 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.39 | mm | 0.0671 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 71.6917): weak steep meniscus; the value lies within
  the spread that rounding of the printed radii, thickness and index allows.
