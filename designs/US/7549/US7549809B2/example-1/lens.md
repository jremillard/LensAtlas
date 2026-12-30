# Miniature camera lens, 4 elements, 5.8 mm, f/2.8

- lens: US7549809B2/example-1
- source: US7549809B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system and
digital apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is
5.8 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 7.962 | 2.14 | 1.5168 / 64.2 | element 1, asphere |
| 3 | -2.876 | 1.003 | air | asphere |
| 4 | -1.615 | 0.7 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -17.223 | 1.65 | 1.53048 / 55.72 | element 3 |
| 6 | -2.271 | 0.147 | air | asphere |
| 7 | 2.592 | 1.31 | 1.53048 / 55.72 | element 4, asphere |
| 8 | 1.985 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.190246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.6485 | -8.6696E-03 | -1.753E-03 | -4.7532E-04 | 0 | 0 |
| 3 | 0.5961 | 1.049E-03 | -5.3218E-04 | 1.4869E-04 | 0 | 0 |
| 4 | -0.46944 | 3.1433E-02 | -2.4853E-03 | 1.2762E-03 | 0 | 0 |
| 6 | -2.3224 | -1.8417E-02 | 4.3578E-03 | -5.7538E-04 | 5.1E-05 | -2.0431E-06 |
| 7 | -1.62841 | -1.9277E-02 | 1.3051E-03 | -6.8297E-05 | 4.8217E-06 | -6.4744E-07 |
| 8 | -2 | -2.1057E-02 | 1.8409E-03 | -8.9877E-05 | -6.5085E-07 | 1.0551E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
