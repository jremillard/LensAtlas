# Miniature camera lens, 4 elements, 2.9 mm, f/2.22

- lens: US9316809B2/embodiment-9
- source: US9316809B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.22
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.9 mm at f/2.22, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.157 | air | stop |
| 2 | 1.249 | 0.737 | 1.542 / 62.9 | element 1, asphere |
| 3 | -10.372 | 0.183 | air | asphere |
| 4 | -1.12 | 0.354 | 1.607 / 26.6 | element 2, asphere |
| 5 | -1.064 | 0.259 | air | asphere |
| 6 | -1.416 | 0.47 | 1.633 / 23.4 | element 3, asphere |
| 7 | -4.134 | 0.079 | air | asphere |
| 8 | 1.191 | 0.468 | 1.566 / 40.2 | element 4, asphere |
| 9 | 0.933 | 0.4 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2792 | 4.1974E-02 | 7.8859E-02 | -7.5859E-01 | 1.508E+00 | -4.2982E-01 | -3.9443E+00 | 3.1711E+00 |
| 3 | -90 | -2.22E-01 | -6.3646E-01 | 1.3498E+00 | -4.0193E+00 | 1.058E+01 | -1.3758E+01 | 6.1682E+00 |
| 4 | -2.2607 | -1.0609E-01 | -6.4946E-01 | 4.046E+00 | -8.3469E+00 | 1.1468E+01 | -1.0909E+01 | 4.734E+00 |
| 5 | -3.6378 | 3.0666E-01 | -5.6677E-01 | 1.9635E+00 | -6.1412E-01 | -3.3424E+00 | 5.292E+00 | -2.282E+00 |
| 6 | -5.8827 | 9.5466E-01 | -3.4163E+00 | 7.8472E+00 | -1.2275E+01 | 1.1054E+01 | -4.6976E+00 | 3.1413E-01 |
| 7 | -1 | 1.8918E-01 | -2.9602E-01 | 4.0334E-01 | -4.1264E-01 | 2.5861E-01 | -8.724E-02 | 1.1888E-02 |
| 8 | -8.4802 | -5.9132E-01 | 6.8142E-01 | -6.2162E-01 | 4.4141E-01 | -1.9383E-01 | 4.4729E-02 | -4.134E-03 |
| 9 | -6.1255 | -3.1366E-01 | 3.1046E-01 | -2.5931E-01 | 1.4629E-01 | -5.2586E-02 | 1.05E-02 | -8.5973E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.1 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.32 | mm | 0.0826 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.07 | mm | 0.177 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
