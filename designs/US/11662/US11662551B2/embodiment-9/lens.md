# Miniature camera lens, 4 elements, 2.41 mm, f/1.44

- lens: US11662551B2/embodiment-9
- source: US11662551B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 1.44
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.41 mm at f/1.44, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 2.877 | 0.99 | 1.639 / 23.5 | element 1, asphere |
| 3 | 16.263 | 0.037 | air | asphere |
| 4 | infinity | 0.278 | air |  |
| 5 | 1.882 | 0.308 | 1.639 / 23.5 | element 2, asphere |
| 6 | 2.159 | 0.362 | air | asphere |
| 7 | -1.693 | 0.561 | 1.639 / 23.5 | element 3, asphere |
| 8 | -1.034 | 0.025 | air | asphere |
| 9 | 1.102 | 0.455 | 1.639 / 23.5 | element 4, asphere |
| 10 | 0.765 | 0.7 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | 4.0583E-01 | -1.7338E+00 | 5.7624E+00 | -1.3296E+01 | 1.8965E+01 | -1.4894E+01 | 4.8942E+00 |
| 3 | 0 | -1.5843E-01 | -1.1178E-02 | 5.5219E-02 | -9.5718E-02 | 2.3511E-01 | -2.9093E-01 | 1.3105E-01 |
| 5 | 0 | -2.2043E-01 | -1.2233E-01 | -1.7282E+00 | 8.8233E+00 | -2.5672E+01 | 4.4158E+01 | -4.3036E+01 |
| 6 | 0 | 5.4948E-02 | -4.5173E-01 | 4.6281E-02 | 1.2246E+00 | -2.9423E+00 | 3.5126E+00 | -2.3623E+00 |
| 7 | -0.96517 | 4.0683E-01 | -6.7892E-01 | 8.6181E-01 | -1.7179E-01 | -7.7729E-01 | 5.3285E-01 | 1.5092E-01 |
| 8 | -1 | 1.0402E-01 | -4.4571E-01 | 1.8552E+00 | -4.9037E+00 | 7.9281E+00 | -7.6605E+00 | 4.2986E+00 |
| 9 | -1 | -3.9442E-01 | 1.6296E-01 | -1.1473E-02 | -2.8894E-02 | 3.928E-03 | 1.1314E-02 | -6.7672E-03 |
| 10 | -1 | -6.5853E-01 | 6.5064E-01 | -5.794E-01 | 3.9954E-01 | -1.9869E-01 | 6.7168E-02 | -1.4468E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 2.1989E+01 | -4.5766E+00 |
| 6 | 8.4933E-01 | -1.256E-01 |
| 7 | -2.195E-01 | 5.0276E-02 |
| 8 | -1.2811E+00 | 1.5574E-01 |
| 9 | 1.5374E-03 | -1.2885E-04 |
| 10 | 1.7788E-03 | -9.4549E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.32 | mm | 0.0426 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.01 | mm | 0.128 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.26 | mm | 0.0661 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
