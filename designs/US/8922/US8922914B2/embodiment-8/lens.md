# Miniature camera lens, 4 elements, 2.34 mm, f/2.83

- lens: US8922914B2/embodiment-8
- source: US8922914B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: 2.83
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.34 mm at f/2.83, with a half field
of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.377 | 0.358 | 1.544 / 55.9 | element 1, asphere |
| 2 | -26.027 | 0.007 | air | asphere |
| 3 | infinity | 0.244 | air | stop |
| 4 | -3.107 | 0.314 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.542 | 0.193 | air | asphere |
| 6 | -7.955 | 0.578 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.722 | 0.134 | air | asphere |
| 8 | 1.23 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.566 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1525 | -2.833E-02 | -2.449E-01 | 9.652E-01 | -1.0354E+01 | 2.7655E+01 | -4.5869E+01 | 0 |
| 2 | -1 | -2.5519E-01 | -6.2462E-02 | -5.6721E+00 | 2.3744E+01 | -6.4717E+01 | 7.6586E+01 | 0 |
| 4 | -12.966 | -8.2297E-01 | -8.1215E-01 | 2.5151E+00 | -1.7323E+01 | 2.9838E+01 | 0 | 0 |
| 5 | 12.979 | -3.2077E-01 | -1.1334E+00 | 4.0864E+00 | -9.4086E+00 | 9.0108E+00 | 0 | 0 |
| 6 | 100 | 5.0184E-01 | -1.7101E+00 | 4.8176E+00 | -1.1247E+01 | 1.975E+01 | -2.1837E+01 | 1.1903E+01 |
| 7 | -3.8739 | -4.3765E-01 | 8.7053E-01 | -1.1327E+00 | 1.066E+00 | 4.9227E-01 | -1.8683E+00 | 1.4397E+00 |
| 8 | -5.9553 | -6.9775E-01 | 2.5441E-01 | 1.1286E+00 | -3.2014E+00 | 3.94E+00 | -2.7881E+00 | 9.2284E-01 |
| 9 | -3.5522 | -6.3808E-01 | 8.382E-01 | -9.4349E-01 | 7.2488E-01 | -3.8897E-01 | 1.2183E-01 | -1.5054E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.54 | mm | 0.0203 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
