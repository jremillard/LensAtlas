# Camera lens, 10 elements, 18.016 mm, f/4.11

- lens: US11513316B2/example-1
- source: US11513316B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.016
- f_number: 4.11
- half_field_deg: 19.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focus
image pickup optical system, and image pickup device and camera system using single focus image
pickup optical system". It has 10 elements and 4 aspheric surfaces. The focal length is 18.016 mm at
f/4.11, with a half field of 19.27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.27035 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.8217 | 1.2462 | 2.001 / 29.1 | element 1 |
| 2 | 19.4895 | 0.2 | air |  |
| 3 | 14.1644 | 0.6 | 1.58699 / 59.5 | element 2, asphere |
| 4 | 7.3014 | 3.0659 | air |  |
| 5 | infinity | 1.7441 | air | stop |
| 6 | -46.7326 | 1.7853 | 1.772 / 50 | element 3, asphere |
| 7 | -5.2409 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | -5.2409 | 0.6 | 1.75211 / 25 | element 5 |
| 9 | -9.2988 | 0.5181 | air |  |
| 10 | -6.1169 | 0.75 | 1.69895 / 30 | element 6 |
| 11 | 29.0408 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | 29.0408 | 2.2116 | 2.001 / 29.1 | element 8 |
| 13 | -14.0194 | 2.1501 | air |  |
| 14 | -12.6251 | 2.4265 | 1.772 / 50 | element 9, asphere |
| 15 | -8.022 | 1.3011 | air | asphere |
| 16 | -46.3085 | 0.7 | 1.80809 / 22.8 | element 10 |
| 17 | infinity | 15.189015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.99573E-05 | 5.01968E-07 | -1.32014E-07 | 2.84445E-09 | 0 | 0 |
| 6 | 0 | 1.72235E-04 | -4.97053E-06 | 5.70084E-06 | -2.3002E-06 | 4.66915E-07 | -3.59489E-08 |
| 14 | 0 | -1.157E-04 | -6.73709E-07 | 5.53616E-08 | -3.201E-10 | 0 | 0 |
| 15 | -0.6087 | -2.73845E-05 | -8.655E-07 | 2.45811E-08 | -2.76025E-11 | 7.17156E-12 | -5.48961E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.0157 | mm | 0.0721 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.18901 | mm | 0.0608 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
