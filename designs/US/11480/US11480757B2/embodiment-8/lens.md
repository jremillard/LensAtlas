# Telephoto lens, 3 elements, 28.21 mm, f/3.53

- lens: US11480757B2/embodiment-8
- source: US11480757B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.21
- f_number: 3.53
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
28.21 mm at f/3.53, with a half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.79 | 1.487 | 1.566 / 37.4 | element 1, asphere |
| 2 | 25.949 | 0.077 | air | asphere |
| 3 | 9.835 | 1.214 | 1.614 / 26 | element 2, asphere |
| 4 | 3.96 | 1.192 | air | asphere |
| 5 | 25.413 | 1.1 | 1.804 / 46.6 | element 3 |
| 6 | -40 | -0.03 | air |  |
| 7 | infinity | 5 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.89064 | 1.0567E-04 | -1.6828E-04 | 2.984E-05 | -2.3569E-06 | 7.2014E-08 | 3.4569E-10 | -4.7557E-11 |
| 2 | 0 | -4.0621E-03 | 1.1054E-03 | -1.6501E-04 | 1.5075E-05 | -8.5628E-07 | 2.7889E-08 | -4.0131E-10 |
| 3 | 0 | -6.3178E-03 | 1.6137E-03 | -2.6694E-04 | 2.6357E-05 | -1.5405E-06 | 4.9646E-08 | -6.8319E-10 |
| 4 | 0 | -4.7849E-03 | 4.8503E-04 | -1.2656E-04 | 1.7133E-05 | -1.4293E-06 | 6.6785E-08 | -1.4529E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.21 | mm | 0.113 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.8 | mm | 0.126 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.72 | mm | 0.0938 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.47 | mm | 0.156 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
