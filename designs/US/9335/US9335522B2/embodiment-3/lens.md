# Miniature camera lens, 6 elements, 3.87 mm, f/2.3

- lens: US9335522B2/embodiment-3
- source: US9335522B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.3
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.87 mm at f/2.3, with a half field of 42.4 degrees.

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
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.393 | 0.503 | 1.535 / 55.7 | element 1, asphere |
| 2 | 16.334 | 0.05 | air | asphere |
| 3 | infinity | 0.276 | air | stop |
| 4 | -54.911 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.224 | 0.273 | air | asphere |
| 6 | -25.85 | 0.803 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.046 | 0.595 | air | asphere |
| 8 | -0.743 | 0.343 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.355 | 0.141 | air | asphere |
| 10 | 2.504 | 0.629 | 1.53 / 55.8 | element 5, asphere |
| 11 | 53.624 | 0.122 | air | asphere |
| 12 | 1.042 | 0.476 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.925 | 0.9 | air | asphere |
| 14 | infinity | 0.35 | 1.517 / 64.2 |  |
| 15 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.79736 | -9.6578E-03 | -7.9311E-03 | 5.9158E-04 | -7.1778E-03 | -4.4324E-03 | 0 | 0 |
| 2 | 88.254 | -3.063E-02 | 7.4552E-03 | -5.0894E-02 | 2.1919E-02 | 3.0319E-06 | 0 | 0 |
| 4 | 90 | -8.4087E-02 | 3.2941E-02 | -1.0065E-02 | -1.2582E-02 | 1.7462E-09 | 0 | 0 |
| 5 | -39.522 | -6.5298E-02 | 3.7858E-02 | -2.4432E-02 | 2.3526E-02 | -1.158E-02 | 0 | 0 |
| 6 | 88.434 | -5.0923E-02 | -4.7298E-02 | 6.3969E-02 | -1.093E-01 | 8.0226E-02 | -1.9485E-02 | 0 |
| 7 | 0.93889 | 3.4805E-03 | -3.6848E-02 | 3.7494E-02 | -2.4363E-02 | 2.0501E-04 | 3.8476E-03 | -1.95E-05 |
| 8 | -1.1311 | 1.9229E-01 | -2.9442E-01 | 2.9458E-01 | -2.0314E-01 | 7.8692E-02 | -1.1908E-02 | -4.6125E-07 |
| 9 | -1.0052 | -1.2061E-02 | 1.124E-02 | -1.284E-02 | 7.793E-03 | -2.0656E-03 | 2.4669E-04 | 0 |
| 10 | -9.3512 | 4.5086E-02 | -1.3185E-02 | 4.3176E-04 | 1.4548E-04 | -1.6337E-05 | 3.9289E-07 | 0 |
| 11 | 90 | 1.0435E-01 | -3.5474E-02 | 4.7123E-03 | -1.5125E-04 | -2.1565E-05 | 1.4188E-06 | 0 |
| 12 | -3.4763 | -6.8856E-03 | -1.4837E-02 | 2.8711E-03 | 1.8286E-04 | -9.1415E-05 | 8.2404E-06 | -2.3899E-07 |
| 13 | -3.0784 | -5.6415E-03 | -1.3557E-02 | 4.4989E-03 | -6.9336E-04 | 5.8328E-05 | -2.595E-06 | 4.7262E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.18 | mm | 0.0414 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.05 | mm | 0.0804 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 37.87 | mm | 0.303 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
