# Telephoto lens, 3 elements, 27.75 mm, f/3.34

- lens: US11480757B2/embodiment-5
- source: US11480757B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.75
- f_number: 3.34
- half_field_deg: 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 4 aspheric surfaces. The focal length is
27.75 mm at f/3.34, with a half field of 5.3 degrees.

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
- Half field: 5.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.46 | 1.561 | 1.639 / 23.5 | element 1, asphere |
| 2 | 18.943 | 0.04 | air | asphere |
| 3 | 10.94 | 1.085 | 1.66 / 20.4 | element 2, asphere |
| 4 | 3.873 | 1.256 | air | asphere |
| 5 | 20.492 | 1.226 | 1.804 / 46.6 | element 3 |
| 6 | -33.022 | -0.188 | air |  |
| 7 | infinity | 5.188 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.71817 | -1.7898E-03 | 8.4072E-05 | -3.6247E-07 | 4.2804E-07 | -1.0923E-07 | 7.2455E-09 | -1.5904E-10 |
| 2 | 0 | -7.0552E-03 | 1.3391E-03 | -1.0644E-04 | 2.6781E-09 | 5.1861E-07 | -2.9438E-08 | 5.1201E-10 |
| 3 | 0 | -4.1561E-03 | 5.9099E-04 | -1.1956E-05 | -9.1976E-06 | 1.1935E-06 | -5.8466E-08 | 1.0318E-09 |
| 4 | 0 | -1.2114E-03 | -7.7809E-04 | 7.2575E-05 | -7.035E-07 | -6.3639E-07 | 5.8423E-08 | -1.8309E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.75 | mm | 0.111 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.64 | mm | 0.117 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.67 | mm | 0.0774 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.89 | mm | 0.127 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
