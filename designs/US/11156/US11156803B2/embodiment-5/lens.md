# Miniature camera lens, 6 elements, 3.21 mm, f/1.81

- lens: US11156803B2/embodiment-5
- source: US11156803B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.21
- f_number: 1.81
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.21 mm at f/1.81, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.37 | air | stop |
| 2 | 1.21 | 0.591 | 1.522 / 62.2 | element 1, asphere |
| 3 | 4.852 | 0.052 | air | asphere |
| 4 | 7.352 | 0.16 | 1.68 / 18.4 | element 2, asphere |
| 5 | 3.538 | 0.178 | air | asphere |
| 6 | infinity | 0.105 | air |  |
| 7 | 15.882 | 0.282 | 1.544 / 56 | element 3, asphere |
| 8 | 12.406 | 0.19 | air | asphere |
| 9 | 7.437 | 0.262 | 1.582 / 30.2 | element 4, asphere |
| 10 | 3.149 | 0.209 | air | asphere |
| 11 | 1.689 | 0.537 | 1.544 / 56 | element 5, asphere |
| 12 | -13.518 | 0.581 | air | asphere |
| 13 | -0.89 | 0.253 | 1.534 / 55.9 | element 6, asphere |
| 14 | -4.125 | 0.15 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.36743 | -2.6641E-02 | -3.7622E-02 | 1.6645E-01 | -6.6859E-01 | 9.6443E-01 | -6.1768E-01 | 0 |
| 3 | 2.8652 | -1.9845E-01 | 3.8312E-01 | -6.5523E-01 | 8.5916E-01 | -8.2247E-01 | 2.9261E-01 | 0 |
| 4 | 36.529 | -2.3995E-01 | 7.4117E-01 | -9.4818E-01 | 7.906E-01 | -1.9369E-01 | 0 | 0 |
| 5 | -26.14 | -3.1706E-03 | 6.2919E-01 | -1.6352E+00 | 4.6882E+00 | -7.7231E+00 | 5.9342E+00 | 0 |
| 7 | 10 | -2.3923E-01 | 3.2386E-01 | -2.26E+00 | 6.645E+00 | -1.0476E+01 | 6.7213E+00 | 0 |
| 8 | -63.988 | -2.4515E-01 | 1.0115E-01 | 7.2136E-01 | -6.3845E+00 | 1.8717E+01 | -2.7994E+01 | 2.1394E+01 |
| 9 | -50 | -5.8385E-01 | 1.5893E+00 | -3.6157E+00 | 5.0812E+00 | -4.3102E+00 | 2.0699E+00 | -4.3637E-01 |
| 10 | -8.0655 | -8.6305E-01 | 1.8951E+00 | -3.2937E+00 | 3.864E+00 | -2.7663E+00 | 1.1623E+00 | -2.6507E-01 |
| 11 | -7.9731 | -2.6879E-01 | 3.5624E-01 | -4.5337E-01 | 4.1357E-01 | -2.9435E-01 | 1.4968E-01 | -4.7181E-02 |
| 12 | 0 | 9.5753E-03 | -1.6415E-01 | 3.4433E-01 | -3.4224E-01 | 1.9455E-01 | -6.7584E-02 | 1.4228E-02 |
| 13 | -3.2263 | -2.0718E-01 | 1.0945E-01 | 1.1282E-01 | -1.3802E-01 | 6.3198E-02 | -1.5695E-02 | 2.2355E-03 |
| 14 | -88.935 | -6.9429E-02 | 5.9523E-02 | -3.5249E-02 | 1.5123E-02 | -5.6985E-03 | 1.5464E-03 | -2.5032E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -6.4565E+00 | 0 |
| 9 | 0 | 0 |
| 10 | 2.541E-02 | 0 |
| 11 | 8.0578E-03 | -5.6766E-04 |
| 12 | -1.6752E-03 | 8.5169E-05 |
| 13 | -1.7228E-04 | 5.5837E-06 |
| 14 | 2.1443E-05 | -7.529E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -107.25 | mm | 0.858 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.59 | mm | 0.0767 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
