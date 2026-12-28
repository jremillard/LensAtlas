# Wide-angle lens, 5 elements, 1.12 mm, f/2.4

- lens: US9864172B1/embodiment-1
- source: US9864172B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.12
- f_number: 2.4
- half_field_deg: 55.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a wide
field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 1.12 mm at f/2.4,
with a half field of 55.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 69.188 | 0.653 | 1.535 / 56 | element 1, asphere |
| 3 | 1.065 | 1.791 | air | asphere |
| 4 | infinity | 0.01 | air | stop |
| 5 | 1.268 | 1.017 | 1.535 / 56 | element 2, asphere |
| 6 | -0.853 | 0.046 | air | asphere |
| 7 | -1.801 | 0.316 | 1.642 / 22.4 | element 3, asphere |
| 8 | 1.933 | 0.042 | air | asphere |
| 9 | 1.926 | 0.965 | 1.535 / 56 | element 4, asphere |
| 10 | -1.953 | 0.048 | air | asphere |
| 11 | 2.024 | 0.431 | 1.642 / 22.4 | element 5, asphere |
| 12 | 1.048 | 0.297 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 242.59 | 6.0253E-02 | -1.829E-02 | 2.977E-03 | -2.0734E-04 |
| 3 | -0.34734 | 9.2402E-02 | 1.4165E-01 | -1.2175E-01 | 3.6467E-02 |
| 5 | -2.9136 | 4.8468E-02 | -6.4485E-03 | -2.8874E-01 | -9.9823E-01 |
| 6 | -5.5156 | -7.2766E-01 | 2.1581E+00 | -5.112E+00 | 3.5195E+00 |
| 7 | -2.3576 | -3.2049E-01 | 1.1582E+00 | -2.5652E+00 | 1.7189E-01 |
| 8 | -24.314 | -1.4152E-02 | 2.076E-01 | 2.2991E-02 | -1.8744E-01 |
| 9 | 0.11467 | -1.182E-02 | -1.2497E-01 | 2.4505E-01 | -1.6142E-01 |
| 10 | -1.8722 | -5.7877E-02 | -4.1638E-02 | -1.5628E-01 | 8.1595E-02 |
| 11 | -28.959 | -2.2387E-01 | -5.0757E-01 | 2.4595E-01 | -6.1202E-02 |
| 12 | -4.4879 | -2.2713E-01 | 2.3273E-02 | 4.3301E-02 | -1.5811E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.12 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.024 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.142 | mm | 0.00914 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.395 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.979 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.059 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -4.09169): printed focal length of the high-dispersion
  lens matches an index at a green wavelength, the table prints d-line type values.
