# Wide-angle lens, 4 elements, 1.15 mm, f/2.04

- lens: US11125976B2/embodiment-1
- source: US11125976B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 2.04
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system comprising
four lenses of −−+−, +−+−, +++− or −++− refractive powers, image capturing unit and electronic
device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.15 mm at f/2.04, with a
half field of 68 degrees.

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
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.333 | 0.193 | 1.545 / 56.1 | element 1, asphere |
| 2 | -1.719 | 0.173 | air | asphere |
| 3 | infinity | 0.078 | air | stop |
| 4 | -73.302 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 27.027 | 0.046 | air | asphere |
| 6 | 68.827 | 0.783 | 1.544 / 56 | element 3, asphere |
| 7 | -0.616 | 0.03 | air | asphere |
| 8 | 0.71 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 9 | 0.485 | 0.23 | air | asphere |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.222 | 3.5493E-01 | -6.8296E-01 | 5.8195E-01 | -1.6164E-01 | -1.1578E-02 | 0 | 0 |
| 2 | -87.546 | 4.2045E-01 | -1.4553E+00 | 2.0964E+00 | -1.0886E+00 | 8.7956E-02 | 0 | 0 |
| 4 | -99 | -9.4598E-03 | -1.6988E+01 | 1.2588E+02 | -5.4315E+02 | 0 | 0 | 0 |
| 5 | 25.938 | 1.6913E+00 | -2.0159E+01 | 7.9089E+01 | -1.4327E+02 | 0 | 0 | 0 |
| 6 | -99 | 2.8198E+00 | -2.2208E+01 | 9.5391E+01 | -2.2759E+02 | 2.8364E+02 | -1.4199E+02 | 0 |
| 7 | -1.9644 | -7.708E-02 | -5.8183E+00 | 3.5099E+01 | -1.0013E+02 | 1.3505E+02 | -6.3463E+01 | 0 |
| 8 | -2.8415 | -2.9316E-01 | -2.0114E+00 | 8.9275E+00 | -1.8867E+01 | 1.4554E+01 | 1.1175E+00 | -3.9465E+00 |
| 9 | -1.78 | -1.0339E+00 | 1.9201E+00 | -3.1143E+00 | 3.0346E+00 | -1.5755E+00 | 3.4195E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -13.2 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.9 | mm | 0.239 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
