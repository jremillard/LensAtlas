# Miniature camera lens, 3 elements, 2.36 mm, f/2.5

- lens: US9146379B2/example-4
- source: US9146379B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.5
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.36 mm at f/2.5, with a half field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.103 | 0.421 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 2.288 | 0.203 | air | asphere |
| 3 | 12.148 | 0.214 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -8.263 | 0.392 | air | asphere |
| 5 | 2.016 | 0.813 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.676 | 0.12 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.992E-02 | 9.329E-01 | -3.45E+00 | -1.902E+01 | 8.701E+01 | 2.025E+02 | -9.578E+02 |
| 2 | 0 | -6.031E-02 | -7.697E-01 | 5.66E+00 | -2.021E+01 | -1.38E+01 | 1.796E+02 | -2.707E+02 |
| 3 | 0 | -8.04E-01 | 3.23E+00 | -1.525E+01 | 4.186E+01 | -2.982E+01 | -3.583E+01 | 1.991E+01 |
| 4 | 0 | -8.988E-01 | 2.515E+00 | -6.756E+00 | 1.153E+01 | 9.1E-01 | 9.309E+00 | -2.823E+01 |
| 5 | 0 | -6.456E-01 | 3.312E-01 | -2.788E-01 | -1.626E-01 | 3.563E-01 | 3.461E-02 | -7.458E-02 |
| 6 | 0 | -2.693E-01 | 5.211E-02 | 1.488E-02 | -1.423E-02 | -5.019E-03 | 5.366E-03 | -1.09E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.23 | mm | 0.0738 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -111.52 | mm | 0.892 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
