# Infrared lens, 6 elements, 3.11 mm, f/1.75

- lens: US12800881B2/embodiment-3
- source: US12800881B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 1.75
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.11 mm at f/1.75, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6802 | 1.564 | 1.553 / 37.4 | element 1, asphere |
| 2 | 11.9133 | 1.968 | air | asphere |
| 3 | infinity | 0.082 | air | stop |
| 4 | 19.992 | 1.211 | 1.526 / 56 | element 2, asphere |
| 5 | -3.2733 | 0.05 | air | asphere |
| 6 | -4.7217 | 0.308 | 1.616 / 23.5 | element 3, asphere |
| 7 | -10.2157 | 0.425 | air | asphere |
| 8 | -28.7957 | 1.848 | 1.54 / 44.8 | element 4, asphere |
| 9 | 5.8592 | 0.056 | air | asphere |
| 10 | 3.8021 | 1.89 | 1.535 / 56 | element 5, asphere |
| 11 | -2.8138 | -1.225 | air | asphere |
| 12 | infinity | 1.276 | air |  |
| 13 | 1.9704 | 0.742 | 1.594 / 26 | element 6, asphere |
| 14 | 1.4143 | 2.599 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.735536 | 2.23396E-02 | -3.10497E-03 | 4.06338E-04 | -3.79832E-05 | 2.33315E-06 | -8.29109E-08 | 1.29652E-09 |
| 2 | -89.9631 | 3.78948E-02 | -3.58393E-03 | 6.20929E-04 | -5.48482E-05 | 2.94249E-05 | -4.74837E-06 | 0 |
| 4 | -87.7243 | 1.39641E-03 | -3.40759E-03 | 1.00308E-03 | -8.7489E-04 | 0 | 0 | 0 |
| 5 | -2.28345 | -2.56082E-02 | 1.30281E-02 | -1.13855E-02 | 3.49651E-03 | -4.20761E-04 | 0 | 0 |
| 6 | -21.8488 | -6.82002E-02 | 4.0669E-02 | -1.72261E-02 | 3.94738E-03 | -3.29759E-04 | 0 | 0 |
| 7 | -60.1955 | -4.22546E-02 | 2.62477E-02 | -5.67238E-03 | 6.04319E-04 | -2.68562E-05 | 0 | 0 |
| 8 | -78.0951 | -2.36691E-02 | 9.60861E-03 | -1.45466E-03 | 1.09222E-04 | -3.41421E-06 | 0 | 0 |
| 9 | 0.887055 | -9.42282E-02 | 2.76051E-02 | -6.12267E-03 | 8.92676E-04 | -8.34898E-05 | 4.60902E-06 | -1.12732E-07 |
| 10 | -1.12777 | -6.25803E-02 | 2.12906E-02 | -4.78561E-03 | 6.84905E-04 | -6.27857E-05 | 3.23863E-06 | -6.81401E-08 |
| 11 | -0.492415 | 3.30394E-02 | -7.6409E-03 | 1.75958E-03 | -2.85567E-04 | 2.75308E-05 | -1.45259E-06 | 3.32405E-08 |
| 13 | -1.98842 | -1.22876E-03 | -2.01996E-03 | 2.25695E-04 | -2.00576E-05 | 8.2738E-07 | 3.51215E-08 | -2.4618E-09 |
| 14 | -2.81136 | 1.4811E-02 | -5.6298E-03 | 8.65684E-04 | -8.60135E-05 | 5.62512E-06 | -2.26734E-07 | 4.29764E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.56 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.85 | mm | 0.0708 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.78 | mm | 0.134 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
