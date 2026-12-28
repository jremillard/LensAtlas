# Telephoto lens, 6 elements, 14.47 mm, f/3.46

- lens: US11262545B2/embodiment-4
- source: US11262545B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.47
- f_number: 3.46
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 14.47 mm at f/3.46, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air |  |
| 2 | 3.198 | 2.028 | 1.545 / 56.1 | element 1, asphere |
| 3 | 37.828 | 0.176 | air | asphere |
| 4 | 9.806 | 0.32 | 1.614 / 26 | element 2, asphere |
| 5 | 2.615 | 0.153 | air | asphere |
| 6 | 4.387 | 0.81 | 1.488 / 70.4 | element 3 |
| 7 | -22.977 | 0.412 | air |  |
| 8 | infinity | 0.22 | air | stop |
| 9 | -22.421 | 0.536 | 1.544 / 56 | element 4, asphere |
| 10 | 4.734 | 0.73 | air | asphere |
| 11 | -7.66 | 0.455 | 1.669 / 19.5 | element 5, asphere |
| 12 | -4.319 | 0.357 | air | asphere |
| 13 | -6.754 | 0.3 | 1.544 / 56 | element 6, asphere |
| 14 | -16.531 | 0.64 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 5.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.52567 | -1.24E-03 | -3.3481E-04 | 4.7922E-05 | -1.2888E-05 | 8.3598E-07 | 0 | 0 |
| 3 | 10 | 1.0793E-02 | -3.0966E-03 | 1.7667E-03 | -5.4602E-04 | 8.1906E-05 | 0 | 0 |
| 4 | 25.909 | -3.914E-02 | 1.9375E-02 | -7.8822E-03 | 1.7124E-03 | -1.878E-04 | 0 | 0 |
| 5 | 1.0559 | -6.1123E-02 | 2.6902E-02 | -1.3215E-02 | 3.4101E-03 | -5.3079E-04 | 0 | 0 |
| 9 | -1 | -3.1299E-03 | 1.0057E-02 | -9.4849E-04 | -1.4774E-03 | 2.6554E-04 | 0 | 0 |
| 10 | 8.9346 | -5.2823E-03 | -8.0661E-04 | 5.3618E-03 | -3.2795E-03 | -1.5939E-04 | 0 | 0 |
| 11 | 22.221 | 2.8514E-02 | -5.5474E-02 | 4.2691E-02 | -1.7836E-02 | 2.9263E-03 | 0 | 0 |
| 12 | -1 | 4.0343E-02 | -7.7303E-02 | 5.8791E-02 | -2.4013E-02 | 3.7842E-03 | 0 | 0 |
| 13 | 9.823 | -9.9439E-03 | -7.4282E-02 | 6.9102E-02 | -3.0083E-02 | 4.9153E-03 | -3.6555E-04 | 6.9239E-05 |
| 14 | -79.264 | -4.4266E-02 | -1.7973E-02 | 1.7757E-02 | -4.2558E-03 | -2.1862E-03 | 1.1773E-03 | -1.5742E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.47 | mm | 0.0579 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.28 | mm | 0.0502 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.63 | mm | 0.061 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.14 | mm | 0.0571 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.03 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.22 | mm | 0.17 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
