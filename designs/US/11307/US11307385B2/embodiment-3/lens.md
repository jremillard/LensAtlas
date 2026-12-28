# Wide-angle lens, 4 elements, 0.76 mm, f/2.04

- lens: US11307385B2/embodiment-3
- source: US11307385B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.76
- f_number: 2.04
- half_field_deg: 58.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.76 mm at f/2.04, with a half field of 58.4 degrees.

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
- Half field: 58.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.861 | 0.4 | 1.545 / 56.1 | element 1, asphere |
| 2 | -4.024 | 0.888 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | 2.756 | 0.512 | 1.534 / 55.9 | element 2, asphere |
| 5 | -14.891 | 0.093 | air | asphere |
| 6 | 0.684 | 0.582 | 1.544 / 56 | element 3, asphere |
| 7 | -0.468 | -0.255 | air | asphere |
| 8 | infinity | 0.285 | air |  |
| 9 | -0.946 | 0.275 | 1.669 / 19.4 | element 4, asphere |
| 10 | 1.078 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.089 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.382 | 6.4734E-01 | -8.6487E-01 | 8.9342E-01 | -6.2461E-01 | 2.9387E-01 | -8.2745E-02 | 9.9807E-03 |
| 2 | -90 | 2.903E+00 | -1.4981E+01 | 9.5457E+01 | -3.8296E+02 | 8.7757E+02 | -1.0199E+03 | 4.6031E+02 |
| 4 | 1.1104 | -8.3525E-01 | -1.1049E+01 | 1.1488E+02 | -1.056E+03 | 2.2512E+03 | -3.9908E+02 | 0 |
| 5 | -90 | -4.7061E+00 | 1.5881E+01 | -8.957E+01 | 3.3402E+02 | -5.0812E+02 | -6.5446E+02 | 1.8061E+03 |
| 6 | -9.0335 | -3.5618E-01 | -1.2671E+00 | -4.5008E+01 | 2.2326E+02 | -3.1903E+02 | 1.086E+02 | 0 |
| 7 | -7.8214 | 1.3982E+00 | -3.4245E+01 | 1.7688E+02 | -4.0401E+02 | 3.8043E+02 | -7.0554E+01 | 0 |
| 9 | -2.4426 | 4.4298E+00 | -8.3641E+01 | 5.2582E+02 | -1.5389E+03 | 1.9956E+03 | -4.3171E+02 | -9.4231E+02 |
| 10 | -16.076 | -6.2579E-01 | -5.62E+00 | 4.6266E+01 | -1.338E+02 | 1.9193E+02 | -1.3829E+02 | 3.9984E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.76 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.62 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.71 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
