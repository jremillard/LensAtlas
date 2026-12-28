# Wide-angle lens, 4 elements, 0.82 mm, f/2.04

- lens: US11307385B2/embodiment-1
- source: US11307385B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.82
- f_number: 2.04
- half_field_deg: 57.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.82 mm at f/2.04, with a half field of 57.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.3 | 0.385 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.505 | 0.757 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 1.982 | 0.451 | 1.534 / 55.9 | element 2, asphere |
| 5 | 1.242 | 0.043 | air | asphere |
| 6 | 0.505 | 0.564 | 1.544 / 56 | element 3, asphere |
| 7 | -0.457 | -0.238 | air | asphere |
| 8 | infinity | 0.268 | air |  |
| 9 | -1.424 | 0.247 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.895 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.891 | 9.6272E-01 | -2.0758E+00 | 3.9698E+00 | -5.1167E+00 | 4.1065E+00 | -1.7948E+00 | 3.162E-01 |
| 2 | 53.515 | 2.0772E+00 | 1.5733E+01 | -2.9497E+02 | 2.426E+03 | -1.0445E+04 | 2.3156E+04 | -2.0502E+04 |
| 4 | -41.192 | 4.1124E-02 | -1.1235E+01 | 1.1066E+02 | -8.909E+02 | 1.5359E+03 | 0 | 0 |
| 5 | -15.944 | -6.6828E+00 | 3.6789E+01 | -2.561E+02 | 1.1269E+03 | -2.6382E+03 | 2.2638E+03 | 0 |
| 6 | -5.8919 | -9.242E-01 | 2.0289E+00 | -4.4042E+01 | 1.3618E+02 | -9.6911E+01 | 0 | 0 |
| 7 | -9.1655 | 2.1002E-01 | -1.147E+01 | 2.4843E+01 | 9.4005E+01 | -4.519E+02 | 4.9837E+02 | 0 |
| 9 | -0.23154 | 3.3284E+00 | -7.3002E+01 | 5.0811E+02 | -1.8358E+03 | 3.8795E+03 | -4.7966E+03 | 2.7508E+03 |
| 10 | -15.511 | -9.8176E-01 | -2.2525E+00 | 3.838E+01 | -1.382E+02 | 2.359E+02 | -2.0153E+02 | 6.9672E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.82 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.56 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
