# Miniature camera lens, 5 elements, 2.61 mm, f/2.06

- lens: US10185125B2/embodiment-4
- source: US10185125B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- f_number: 2.06
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.61 mm at f/2.06, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.225 | 0.362 | 1.545 / 56 | element 1, asphere |
| 2 | 2.78 | 0.057 | air | asphere |
| 3 | infinity | 0.178 | air | stop |
| 4 | -7.303 | 0.385 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.547 | 0.03 | air | asphere |
| 6 | -5.168 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 7 | 5.166 | 0.371 | air | asphere |
| 8 | -1.717 | 0.625 | 1.584 / 28.2 | element 4, asphere |
| 9 | -0.509 | 0.03 | air | asphere |
| 10 | 4.355 | 0.332 | 1.639 / 23.3 | element 5, asphere |
| 11 | 0.555 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.2778 | -1.0811E-01 | 1.2201E-01 | -9.7945E-01 | 5.0057E-01 | 2.0001E+00 | -4.9632E+00 | 0 |
| 2 | -2.9383 | -4.0031E-03 | -2.174E-01 | 2.8781E-01 | -2.3879E+00 | 2.039E+00 | 0 | 0 |
| 4 | 16.267 | -9.682E-02 | -3.6494E-01 | -8.4946E-01 | 6.049E+00 | -2.0819E+01 | 1.851E+01 | 0 |
| 5 | 0.62656 | -7.9552E-01 | 4.8278E+00 | -1.7397E+01 | 2.8328E+01 | -1.9371E+01 | 0 | 0 |
| 6 | 23.893 | -1.4027E+00 | 6.1816E+00 | -2.0098E+01 | 3.2337E+01 | -2.7089E+01 | 7.0468E+00 | 0 |
| 7 | -60.299 | -7.6294E-01 | 2.2359E+00 | -5.6683E+00 | 8.9491E+00 | -8.7626E+00 | 3.9645E+00 | 0 |
| 8 | -0.34945 | -4.87E-01 | 1.5546E+00 | -8.5303E+00 | 2.4037E+01 | -3.4165E+01 | 2.4181E+01 | -6.7236E+00 |
| 9 | -3.8678 | -6.5258E-01 | 9.7029E-01 | -1.4537E+00 | 5.5346E-01 | 1.3548E+00 | -1.4319E+00 | 3.9574E-01 |
| 10 | -11.843 | -1.9433E-01 | -5.1458E-02 | 2.9026E-01 | -2.7212E-01 | 1.1818E-01 | -2.5175E-02 | 2.1475E-03 |
| 11 | -6.0858 | -1.6172E-01 | 8.7841E-02 | -2.7984E-02 | 3.6161E-03 | 1.0456E-04 | -8.291E-05 | 7.9189E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.53 | mm | 0.0282 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
