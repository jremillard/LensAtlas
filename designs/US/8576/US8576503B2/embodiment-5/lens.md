# Miniature camera lens, 4 elements, 3.26 mm, f/2.65

- lens: US8576503B2/embodiment-5
- source: US8576503B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.65
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.26 mm at f/2.65, with a
half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.173 | air | stop |
| 2 | 1.11095 | 0.559 | 1.53 / 55.8 | element 1, asphere |
| 3 | 4.7619 | 0.159 | air | asphere |
| 4 | -21.2766 | 0.274 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.9395 | 0.518 | air | asphere |
| 6 | -1.24035 | 0.348 | 1.583 / 30.2 | element 3, asphere |
| 7 | -2.47935 | 0.05 | air | asphere |
| 8 | 0.98555 | 0.866 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.51387 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.571015 | 5.6488E-02 | 1.92404E-01 | -1.78988E-01 | -9.7772E-02 | 2.45215E-08 | 0 |
| 3 | 24.4971 | -4.94792E-03 | -8.28671E-01 | 1.46467E+00 | -3.5217E+00 | -1.90835E-07 | 0 |
| 4 | -1 | -1.46219E-01 | -1.0921E+00 | 1.65675E+00 | -4.08563E+00 | 9.14555E-08 | 0 |
| 5 | 6.1122 | 6.12581E-02 | -6.30114E-01 | 1.06303E+00 | -8.49763E-01 | 8.22213E-01 | 0 |
| 6 | -14.8592 | -2.49725E-02 | -2.24217E-01 | 1.79194E-01 | -8.99877E-03 | -2.85774E-01 | 0 |
| 7 | 3.435 | -2.968E-01 | 4.80275E-01 | -3.21904E-01 | 7.28975E-02 | 2.69903E-02 | 0 |
| 8 | -8.25452 | -2.21896E-01 | 1.40494E-01 | -3.72843E-02 | 3.81633E-03 | 1.72255E-04 | -5.0649E-05 |
| 9 | -2.21152 | -1.88384E-01 | 8.34276E-02 | -2.68082E-02 | 5.2335E-03 | -4.42651E-04 | 3.92919E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
