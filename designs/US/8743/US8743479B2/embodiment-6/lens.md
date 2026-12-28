# Miniature camera lens, 5 elements, 3 mm, f/2.4

- lens: US8743479B2/embodiment-6
- source: US8743479B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.4
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.4, with a
half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.43742 | 0.445 | 1.53 / 55.8 | element 1, asphere |
| 2 | 8.4197 | 0.034 | air | asphere |
| 3 | infinity | 0.154 | air | stop |
| 4 | 5.2146 | 0.285 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.88247 | 0.14 | air | asphere |
| 6 | 14.885 | 0.453 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.46977 | 0.379 | air | asphere |
| 8 | -0.71428 | 0.283 | 1.607 / 26.6 | element 4, asphere |
| 9 | -0.79319 | 0.106 | air | asphere |
| 10 | 4.2452 | 0.815 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.15645 | 0.45 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.217473 | -1.4097E-02 | 1.49962E-01 | -6.21006E-01 | 1.31164E+00 | -1.2497E+00 | 8.55181E-02 | 0 |
| 2 | -1 | -1.51025E-01 | 2.09152E-01 | -4.36402E-01 | 3.52083E-01 | -3.72649E-01 | -1.22675E-01 | 0 |
| 4 | 0.0122777 | -5.03613E-01 | 7.41048E-01 | -1.54302E+00 | 1.18412E+00 | 1.38084E-02 | 7.84953E-02 | 0 |
| 5 | -14.3182 | -2.39379E-01 | 3.71405E-01 | -4.68363E-01 | 1.04413E-02 | 5.23453E-02 | -4.25529E-02 | 0 |
| 6 | -1 | -2.28282E-01 | 2.58709E-02 | 7.53003E-01 | -3.67018E-01 | -1.723E+00 | 2.95975E+00 | -1.818E+00 |
| 7 | 1.47349 | -1.23882E-02 | 4.19594E-02 | 9.9783E-02 | 6.19564E-01 | -4.48899E-01 | 1.26694E-01 | 0 |
| 8 | -1.87964 | 2.09114E-01 | -8.04085E-01 | 1.21626E+00 | -1.13344E+00 | 2.15484E-01 | 4.14914E-01 | -3.81989E-01 |
| 9 | -0.71151 | 4.58503E-01 | -4.22906E-01 | 1.20244E-01 | 1.98288E-01 | -1.26124E-01 | -1.48353E-01 | 1.34126E-01 |
| 10 | -20 | -2.38446E-01 | 9.06756E-02 | -5.4773E-02 | 1.40172E-02 | 7.85177E-03 | 5.04703E-04 | -1.35532E-03 |
| 11 | -7.58294 | -8.25898E-02 | 4.05263E-02 | -2.02836E-02 | 5.7604E-03 | -1.00518E-03 | 8.92783E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 33.3 | mm | 0.266 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
