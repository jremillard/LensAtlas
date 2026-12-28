# Miniature camera lens, 5 elements, 3.973 mm, f/2.25

- lens: US8953256B2/embodiment-8
- source: US8953256B2
- example: Embodiment 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.973
- f_number: 2.25
- half_field_deg: 35.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.973 mm at f/2.25, with a half field of 35.36
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.798 | 0.658 | 1.497 / 81.61 | element 1, asphere |
| 2 | -4.847 | 0.128 | air | stop, asphere |
| 3 | -2.136 | 0.28 | 1.5837 / 30.13 | element 2, asphere |
| 4 | -33.794 | 0.099 | air | asphere |
| 5 | 1.417 | 0.28 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 1.66 | 0.635 | air | asphere |
| 7 | -3.018 | 0.746 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.988 | 0.05 | air | asphere |
| 9 | -5.267 | 0.767 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.399 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.675 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9857 | -5.883E-02 | 1.993E-02 | -1.502E-01 | 1.74E-01 | -1.545E-01 | 4.972E-02 | -1.251E-04 |
| 2 | 0 | 1.656E-02 | -7.838E-02 | 6.235E-02 | -6.231E-02 | 2.767E-02 | 3.235E-02 | -3.164E-02 |
| 3 | 0 | 2.983E-01 | -3.529E-01 | 3.171E-01 | 7.763E-02 | -4.565E-01 | 4.687E-01 | -1.822E-01 |
| 4 | 0 | -1.421E-02 | 7.156E-03 | 2.153E-02 | -1.701E-02 | 6.676E-02 | -5.767E-02 | -7.793E-03 |
| 5 | 0 | -3.046E-01 | 1.167E-01 | -3.441E-01 | 4.981E-01 | -2.527E-01 | 2.941E-02 | -1.389E-02 |
| 6 | 0 | -1.023E-02 | -2.648E-01 | 2.24E-01 | 2.438E-02 | -9.649E-02 | 3.818E-02 | -5.407E-03 |
| 7 | 0 | 2.546E-02 | -6.695E-03 | -3.315E-02 | 1.393E-01 | -1.815E-01 | 1.067E-01 | -2.663E-02 |
| 8 | -0.6215 | 2.66E-01 | -1.911E-01 | 1.49E-01 | -3.423E-02 | 5.954E-04 | -2.257E-03 | 9.1E-04 |
| 9 | 0 | -5.1E-02 | 1.173E-02 | 1.946E-02 | -1.116E-02 | 2.483E-03 | -2.395E-04 | 1.364E-06 |
| 10 | -8.866 | -8.188E-02 | 4.682E-02 | -2.244E-02 | 7.206E-03 | -1.49E-03 | 1.764E-04 | -8.989E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.973 | mm | 0.0159 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.728 | mm | 0.0218 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.918 | mm | 0.0313 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.432 | mm | 0.0195 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.36 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
