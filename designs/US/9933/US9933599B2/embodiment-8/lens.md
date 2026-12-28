# Miniature camera lens, 5 elements, 2.963 mm, f/2

- lens: US9933599B2/embodiment-8
- source: US9933599B2
- example: Embodiment 8, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.963
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.963 mm at
f/2, with a half field of 44 degrees.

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
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.159675 | air | stop |
| 2 | 1.62838 | 0.349975 | 1.565 / 58 | element 1, asphere |
| 3 | 3.52515 | 0.356676 | air | asphere |
| 4 | -5.22041 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -5.81363 | 0.062994 | air | asphere |
| 6 | 2.70541 | 0.231519 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.5644 | 0.222037 | air | asphere |
| 8 | -1.6661 | 0.995981 | 1.565 / 58 | element 4, asphere |
| 9 | -0.73139 | 0.05 | air | asphere |
| 10 | 1.97701 | 0.380879 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.74303 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.899938 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.901187 | 3.13191E-01 | -3.57978E-01 | 1.98448E-01 | 2.83655E-01 | -5.29652E-01 | -2.06751E-08 |
| 3 | -6.211332 | 9.44287E-03 | -5.23222E-02 | -1.63927E-01 | 1.71183E-01 | -3.63159E-01 | 4.80581E-10 |
| 4 | -50 | -1.08826E-01 | -1.11693E-01 | 4.20307E-02 | -6.36198E-01 | 7.83504E-01 | -4.78932E-08 |
| 5 | -10.999188 | -3.49158E-01 | 4.01747E-01 | -2.92187E-01 | -9.38719E-01 | 2.20287E+00 | -1.04059E+00 |
| 6 | -1.90626 | -4.74035E-01 | 2.5606E-01 | -4.92622E-01 | -2.61313E-01 | 1.58272E+00 | -1.10368E+00 |
| 7 | -10.667225 | -5.44263E-02 | -1.71623E-01 | 1.08391E-01 | 9.03691E-02 | -1.36406E-01 | 3.96686E-02 |
| 8 | -0.364191 | 1.29526E-01 | 1.19642E-01 | -7.92533E-02 | -9.53152E-02 | 1.02568E-01 | -2.47482E-02 |
| 9 | -3.747481 | -1.752E-01 | 7.03414E-02 | -1.56242E-02 | -8.62865E-03 | 2.53133E-03 | 2.41719E-03 |
| 10 | 0.422877 | -1.94793E-01 | 7.36794E-03 | 1.72611E-02 | -2.08182E-02 | 8.77714E-03 | -1.60355E-03 |
| 11 | -5.10378 | -7.5418E-02 | 9.33807E-03 | -1.10257E-03 | 6.84566E-05 | -2.87435E-05 | 2.6786E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96306 | mm | 0.0119 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.00546 | mm | 0.04 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -90.0806 | mm | 0.721 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.4761 | mm | 0.124 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.66021 | mm | 0.0133 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.06909 | mm | 0.0166 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 15.6133): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
