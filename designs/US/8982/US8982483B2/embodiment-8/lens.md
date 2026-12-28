# Miniature camera lens, 4 elements, 3.65 mm, f/2.8

- lens: US8982483B2/embodiment-8
- source: US8982483B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.8
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.65 mm at f/2.8, with a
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
| 1 | 2.48101 | 0.452 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.797 | 0.004 | air | asphere |
| 3 | infinity | 0.135 | air | stop |
| 4 | -2.49087 | 0.38 | 1.607 / 26.6 | element 2, asphere |
| 5 | -9.0413 | 1 | air | asphere |
| 6 | 12.8982 | 1.194 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.16189 | 0.431 | air | asphere |
| 8 | -0.97484 | 0.32 | 1.583 / 30.2 | element 4, asphere |
| 9 | -19.6369 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.87192 | 1.2394E-03 | -1.05364E-02 | 2.63231E-02 | -1.13445E-02 | -3.73396E-02 |
| 2 | -36.2045 | 1.13078E-02 | 1.6429E-02 | -4.92519E-02 | -2.83581E-02 | -1.12494E-03 |
| 4 | -1.86367 | 2.04438E-01 | -9.82662E-02 | -2.35686E-01 | 2.33035E-01 | -1.33896E-02 |
| 5 | 9.9915 | 1.37504E-01 | -1.14949E-01 | 1.39176E-02 | -4.22944E-03 | 1.6167E-02 |
| 6 | 9.99694 | -4.33619E-02 | -5.74402E-03 | 8.38488E-03 | -3.69761E-03 | -1.47195E-04 |
| 7 | -0.823274 | 2.99948E-02 | -3.34294E-02 | 2.45732E-02 | -8.54797E-03 | 1.37755E-03 |
| 8 | -0.921792 | 3.08283E-02 | -1.3217E-02 | 6.51375E-03 | -6.1473E-04 | -2.21461E-04 |
| 9 | -1 | -1.2922E-02 | -3.72086E-03 | -7.0268E-05 | 9.96589E-05 | -4.26718E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
