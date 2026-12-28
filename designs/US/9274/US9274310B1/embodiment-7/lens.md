# Miniature camera lens, 3 elements, 2.076 mm, f/2.25

- lens: US9274310B1/embodiment-7
- source: US9274310B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.076
- f_number: 2.25
- half_field_deg: 40.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens". It has 3
elements and 6 aspheric surfaces. The focal length is 2.076 mm at f/2.25, with a half field of 40.57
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
- Half field: 40.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.17 | 0.32 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | 3.1 | 0.54 | air | asphere |
| 3 | -2.55 | 0.74 | 1.544 / 55.9 | element 2, asphere |
| 4 | -0.62 | 0.03 | air | asphere |
| 5 | 0.98 | 0.26 | 1.607 / 26.6 | element 3, asphere |
| 6 | 0.43 | 0.35 | air | asphere |
| 7 | infinity | 0.61 | 1.517 / 64.2 |  |
| 8 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.2246 | 6.2149E-01 | -6.9337E-01 | 1.501E+00 | -9.2294E-01 | -3.96E-02 | 1.5917E-01 | 0 |
| 2 | 13.686 | 1.0947E-01 | 6.5161E-02 | 1.1373E+00 | -1.0081E+00 | 7.9561E-01 | -6.8065E-06 | 0 |
| 3 | -4.3706 | -3.7852E-02 | -1.0806E+00 | 1.0263E+00 | 7.0516E-01 | 7.0256E-01 | -6.5012E-01 | 0 |
| 4 | -3.4106 | -5.4883E-01 | 6.1699E-01 | -1.1971E+00 | 1.188E+00 | -6.4657E-01 | 6.1851E-01 | 0 |
| 5 | -18.079 | -5.2449E-01 | 3.9594E-02 | 4.6595E-01 | -3.1272E-01 | 5.0494E-02 | -1.1235E-03 | 0 |
| 6 | -4.1534 | -4.1794E-01 | 3.9702E-01 | -2.6307E-01 | 1.1131E-01 | -2.3385E-02 | 5.6122E-04 | 2.3182E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.076 | mm | 0.0083 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.25 | mm | 0.026 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.32 | mm | 0.0106 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -1.53662): radii printed to two decimals (0.98/0.43)
  give -1.537 against the printed -1.52.
