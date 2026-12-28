# Miniature camera lens, 4 elements, 3.88 mm, f/2.9

- lens: US8879173B2/example-4
- source: US8879173B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.9
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.88 mm at f/2.9, with a half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.465 | 0.34 | 1.6142 / 26 | element 1, asphere |
| 2 | 1.448 | 0.15 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.135 | 0.5 | 1.5247 / 56.2 | element 2, asphere |
| 5 | 40.467 | 1.125 | air | asphere |
| 6 | -0.569 | 0.35 | 1.6142 / 26 | element 3, asphere |
| 7 | -1.093 | 0.02 | air | asphere |
| 8 | 1.005 | 0.86 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.14 | 0.28 | air | asphere |
| 10 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 11 | infinity | 1.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9922 | -1.742E-01 | 2.709E-02 | 5.347E-02 | -1.171E-01 | -5.845E-03 | 1.993E-01 | -1.377E-01 |
| 2 | -7.709 | -7.554E-02 | -1.682E-01 | 1.2E-01 | 2.797E-01 | -8.835E-03 | -8.252E-01 | 4.638E-01 |
| 4 | -3.15 | 1.163E-01 | -2.665E-02 | 3.458E-02 | 8.884E-02 | -8.052E-02 | -1.414E-01 | 2.69E-01 |
| 5 | -3177 | 7.084E-02 | 5.404E-02 | -2.26E-02 | -1.236E-01 | 3.306E-02 | 7.744E-03 | 2.109E-01 |
| 6 | -3.005 | -2.372E-01 | -2.654E-01 | 1.618E-02 | 8.959E-02 | -2.184E-02 | -1.415E-01 | -4.499E-02 |
| 7 | -3.065 | -1.049E-01 | -2.78E-02 | -5.889E-03 | 9.94E-03 | 1.075E-02 | 4.766E-03 | -2.564E-03 |
| 8 | -7.241 | -5.166E-03 | -1.886E-03 | 3.678E-04 | 8.219E-05 | -3.132E-06 | -4.627E-06 | 3.669E-07 |
| 9 | -10.99 | -1.009E-02 | -9.874E-04 | 5.96E-05 | 1.283E-05 | 2.616E-06 | 6.416E-07 | -2.415E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
