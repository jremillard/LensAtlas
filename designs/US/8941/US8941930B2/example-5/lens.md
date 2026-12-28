# Miniature camera lens, 3 elements, 1.56 mm, f/2.3

- lens: US8941930B2/example-5
- source: US8941930B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.3
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.56 mm at f/2.3, with a half field of
39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.88 | 0.329 | 1.5351 / 56.1 | element 1, stop, asphere |
| 2 | 84.278 | 0.217 | air | asphere |
| 3 | -0.703 | 0.298 | 1.5351 / 56.1 | element 2, asphere |
| 4 | -0.779 | 0.257 | air | asphere |
| 5 | 0.511 | 0.206 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.448 | 0.3 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.692 | 1.634E+00 | -8.463E+00 | 3.312E+01 | -1.021E+02 | 1.954E+01 | 0 | 0 |
| 2 | 0 | -1.502E-01 | -5.393E+00 | -7.455E+00 | 1.753E+02 | -7.763E+02 | 0 | 0 |
| 3 | -1.565 | -1.394E-01 | -2.613E+01 | 3.678E+02 | -2.49E+03 | 8.554E+03 | -6.906E+03 | -2.761E+04 |
| 4 | 0 | -1.057E+00 | 1.187E+01 | -6.495E+01 | 2.81E+02 | -3.047E+02 | -4.977E+02 | 6.221E+02 |
| 5 | -2.448 | -1.301E+00 | 2.661E+00 | -4.384E+00 | 4.78E+00 | -2.619E+00 | 5.12E-01 | 0 |
| 6 | -2.23 | -9.976E-01 | 1.557E+00 | -1.408E+00 | 2.184E-01 | 5.681E-01 | -3.095E-01 | 1.956E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
