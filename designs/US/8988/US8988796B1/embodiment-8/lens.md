# Wide-angle lens, 4 elements, 1.68 mm, f/2.1

- lens: US8988796B1/embodiment-8
- source: US8988796B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 2.1
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.68 mm at f/2.1, with a half field of 46 degrees.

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
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.787 | 0.278 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.133 | 0.022 | air | asphere |
| 3 | infinity | 0.145 | air | stop |
| 4 | -3.839 | 0.668 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.668 | 0.194 | air | asphere |
| 6 | -0.273 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | -0.569 | 0.03 | air | asphere |
| 8 | 0.784 | 0.496 | 1.53 / 55.8 | element 4, asphere |
| 9 | 5.992 | 0.4 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3232 | 1.6281E-02 | 1.5823E-01 | 5.9941E-01 | -1.3812E+01 | 4.5317E+01 | -4.446E+01 | -4.7734E+01 |
| 2 | 53.151 | -1.2122E-02 | -1.194E+00 | 1.2093E+01 | -2.0003E+01 | -1.4998E+03 | 1.2389E+04 | -2.9058E+04 |
| 4 | 51.693 | -2.5602E-01 | -1.0332E+00 | 1.0464E+01 | -1.994E+02 | 1.213E+03 | -4.4615E+03 | 6.2425E+03 |
| 5 | -0.59308 | -1.1508E-01 | -6.8787E-01 | -9.7964E-02 | -6.2734E+00 | 2.8529E+01 | -4.4589E+01 | 2.7908E+01 |
| 6 | -1.0578 | 4.0391E+00 | -2.6571E+01 | 1.2417E+02 | -3.9394E+02 | 8.2748E+02 | -9.7331E+02 | 4.7213E+02 |
| 7 | -3.0032 | 9.4553E-02 | -4.417E+00 | 1.9085E+01 | -4.1568E+01 | 5.5376E+01 | -4.1902E+01 | 1.3653E+01 |
| 8 | -0.86121 | -6.6716E-01 | 1.1395E+00 | -1.7698E+00 | 1.6239E+00 | -8.6944E-01 | 2.5418E-01 | -3.1838E-02 |
| 9 | 5.661 | 7.7788E-01 | -1.2944E+00 | 1.0967E+00 | -5.7605E-01 | 1.8609E-01 | -3.3617E-02 | 2.5144E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.18 | mm | 0.00944 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
