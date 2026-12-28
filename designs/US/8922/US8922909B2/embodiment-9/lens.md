# Miniature camera lens, 5 elements, 3.69 mm, f/2.5

- lens: US8922909B2/embodiment-9
- source: US8922909B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.5
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.69 mm at f/2.5, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop |
| 2 | 1.52 | 0.387 | 1.543 / 56.5 | element 1, asphere |
| 3 | 29.242 | 0.085 | air | asphere |
| 4 | 3.037 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.437 | 0.253 | air | asphere |
| 6 | -60.133 | 0.344 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.482 | 0.297 | air | asphere |
| 8 | -0.638 | 0.264 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.185 | 0.085 | air | asphere |
| 10 | 1.904 | 1.154 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1000 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.84942 | -1.4163E-02 | -1.1809E-02 | 2.2841E-02 | -1.1506E-01 | 2.0941E-01 | -2.2684E-01 | 7.1392E-02 |
| 3 | 5 | 9.7591E-03 | 1.529E-02 | 1.0224E-01 | -3.0889E-01 | 2.8111E-01 | -2.2442E-01 | 7.2363E-02 |
| 4 | -51.195 | -1.5521E-02 | 4.9094E-02 | -3.6905E-02 | -1.6298E-02 | -4.0517E-02 | 2.105E-02 | 3.3764E-03 |
| 5 | -7.6806 | 7.4081E-02 | 2.3565E-02 | -3.5074E-01 | 1.5375E+00 | -2.9438E+00 | 2.6926E+00 | -9.1648E-01 |
| 6 | 5 | -7.4291E-02 | 3.5861E-03 | 2.6136E-03 | -4.593E-02 | -4.0887E-02 | 2.9846E-01 | -1.9688E-01 |
| 7 | 3.1219 | 3.7833E-02 | -1.3905E-01 | 4.5473E-01 | -6.7082E-01 | 6.2922E-01 | -2.2794E-01 | 2.7383E-02 |
| 8 | -3.3345 | -2.1195E-01 | 2.5214E-01 | -4.2494E-02 | -3.8403E-02 | 8.531E-03 | 2.4778E-02 | -1.5273E-02 |
| 9 | -0.6752 | 7.8531E-02 | 1.4509E-02 | 3.1277E-02 | -4.728E-03 | -4.997E-03 | -7.8422E-04 | 1.533E-03 |
| 10 | -37.148 | -1.1881E-01 | 6.0938E-02 | -2.9963E-02 | 1.0496E-02 | -1.6264E-03 | 7.2885E-05 | -2.6697E-06 |
| 11 | -14.95 | -5.9456E-02 | 1.519E-02 | -4.2929E-03 | 5.3201E-04 | 6.0534E-06 | -1.182E-05 | 7.9535E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
