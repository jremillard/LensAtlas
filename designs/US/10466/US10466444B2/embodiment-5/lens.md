# Miniature camera lens, 6 elements, 7.5 mm, f/2.27

- lens: US10466444B2/embodiment-5
- source: US10466444B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.27
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.5 mm at f/2.27, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.828 | air | stop |
| 2 | 2.077 | 0.832 | 1.545 / 56.1 | element 1, asphere |
| 3 | 11.16 | 0.04 | air | asphere |
| 4 | 5.051 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.582 | 0.498 | air | asphere |
| 6 | infinity | -0.458 | air |  |
| 7 | 2.498 | 0.645 | 1.544 / 56 | element 3, asphere |
| 8 | 4.931 | 1.117 | air | asphere |
| 9 | 20.758 | 0.235 | 1.566 / 37.4 | element 4, asphere |
| 10 | 2.339 | 0.372 | air | asphere |
| 11 | infinity | 1.142 | air |  |
| 12 | -4.653 | 0.611 | 1.669 / 19.5 | element 5, asphere |
| 13 | -2.431 | 0.061 | air | asphere |
| 14 | -1.945 | 0.25 | 1.544 / 56 | element 6, asphere |
| 15 | -3.717 | 0.3 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.24609 | -6.1361E-03 | 3.8756E-03 | -8.9404E-04 | -1.3984E-03 | 9.9494E-04 | -2.254E-04 | 0 |
| 3 | 25.392 | 2.9123E-02 | 3.2669E-02 | -6.2505E-02 | 4.6323E-02 | -1.5439E-02 | 1.9005E-03 | 0 |
| 4 | -95.977 | 1.0517E-01 | -1.0071E-01 | 4.32E-02 | -2.4468E-04 | -4.2025E-03 | 7.6092E-04 | 0 |
| 5 | -26.133 | 1.8151E-01 | -1.3319E-01 | -7.3565E-03 | 8.2786E-02 | -4.432E-02 | 7.1809E-03 | 0 |
| 7 | -12.106 | 9.6018E-02 | 8.1091E-02 | -2.3501E-01 | 2.2201E-01 | -9.193E-02 | 1.3886E-02 | 0 |
| 8 | 2.2757 | -4.7545E-02 | 5.3958E-02 | -7.484E-02 | 5.7828E-02 | -2.4306E-02 | 4.0471E-03 | 0 |
| 9 | -99 | -3.2477E-01 | 1.8821E-01 | -8.6589E-02 | 3.1711E-02 | -1.8108E-02 | 4.2662E-03 | 3.9648E-03 |
| 10 | -11.461 | -1.4206E-01 | 1.1695E-01 | 1.5763E-01 | -4.2753E-01 | 5.1219E-01 | -3.1283E-01 | 8.0612E-02 |
| 12 | 3.6193 | -1.8668E-02 | 2.9422E-03 | -8.6356E-02 | 1.4102E-01 | -1.0344E-01 | 3.512E-02 | -4.384E-03 |
| 13 | -0.10585 | -6.7722E-02 | 2.9489E-02 | 9.3888E-03 | -1.5542E-02 | 4.8536E-03 | -7.4142E-04 | 1.1393E-04 |
| 14 | -9.6001 | -2.7691E-01 | 3.9315E-01 | -2.9595E-01 | 1.2624E-01 | -3.0431E-02 | 3.9266E-03 | -2.132E-04 |
| 15 | -5.4009 | -9.588E-02 | 2.0372E-01 | -1.9761E-01 | 1.0083E-01 | -2.8986E-02 | 4.441E-03 | -2.8008E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.54 | mm | 0.0363 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.19 | mm | 0.0655 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.51 | mm | 0.0681 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.68 | mm | 0.0374 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.86 | mm | 0.0549 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.89 | mm | 0.0631 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
