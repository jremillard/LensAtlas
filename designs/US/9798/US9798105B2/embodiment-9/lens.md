# Wide-angle lens, 4 elements, 1.43 mm, f/2.45

- lens: US9798105B2/embodiment-9
- source: US9798105B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.43
- f_number: 2.45
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.43 mm at f/2.45, with a half field of 65 degrees.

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
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.662 | 1.49 | 1.544 / 56 | element 1, asphere |
| 2 | 3.101 | 1.678 | air | asphere |
| 3 | 7.715 | 1.65 | 1.66 / 20.4 | element 2, asphere |
| 4 | 4.545 | 0.194 | air | asphere |
| 5 | infinity | 0.051 | air | stop |
| 6 | 1.369 | 1.22 | 1.544 / 56 | element 3, asphere |
| 7 | -1.054 | 0.129 | air | asphere |
| 8 | 8.333 | 0.354 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.241 | 0.2 | air | asphere |
| 10 | infinity | 0.42 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.6 | 1.517 / 64.2 |  |
| 13 | infinity | 0.822 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.615 | 7.1822E-03 | -4.019E-04 | 1.1968E-05 | -1.701E-07 |
| 2 | -17.761 | 1.1697E-01 | -3.37E-02 | 1.3192E-02 | 0 |
| 3 | -0.23509 | -4.6613E-02 | 1.8186E-02 | -1.5037E-02 | 3.888E-03 |
| 4 | 34.38 | -1.8422E-01 | 9.1967E-02 | 3.967E-02 | -3.4326E-01 |
| 6 | -2.0382 | -8.8644E-02 | 1.1529E-01 | -1.7692E-01 | 0 |
| 7 | -1.4371 | 1.008E-01 | -2.455E-01 | 1.541E-01 | -8.2296E-02 |
| 8 | -48.452 | -3.7871E-01 | 3.6087E-01 | -6.6833E-01 | 3.9683E-01 |
| 9 | -8.953 | -1.0106E-01 | 2.6459E-02 | -1.4171E-02 | 1.5614E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.43 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.14 | mm | 0.169 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
