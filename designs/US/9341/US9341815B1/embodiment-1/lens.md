# Miniature camera lens, 3 elements, 2.12 mm, f/2.85

- lens: US9341815B1/embodiment-1
- source: US9341815B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.85
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.12 mm at f/2.85, with a half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.019 | 0.694 | 1.53 / 55.8 | element 1, asphere |
| 2 | -4.848 | -0.005 | air | asphere |
| 3 | infinity | 0.174 | air | stop |
| 4 | -0.988 | 0.811 | 1.583 / 30.2 | element 2, asphere |
| 5 | -0.407 | 0.035 | air | asphere |
| 6 | -1.429 | 0.343 | 1.639 / 23.5 | element 3, asphere |
| 7 | 0.751 | 0.3 | air | asphere |
| 8 | infinity | 0.175 | 1.517 / 64.2 |  |
| 9 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.18008 | 1.0496E-02 | -9.9601E-02 | -1.6964E-01 | -9.5771E-01 | -2.1512E+00 | 0 | 0 |
| 2 | 88.866 | -3.3477E-01 | -2.4522E+00 | 1.9039E-01 | 1.7486E+01 | 7.7858E+02 | 0 | 0 |
| 4 | -0.46646 | -1.249E+00 | 1.4456E+00 | -9.9431E+00 | -4.8123E+02 | 4.2192E+03 | -6.8951E+03 | 0 |
| 5 | -4.1456 | -3.2062E+00 | 1.6991E+01 | -5.9613E+01 | 1.0329E+02 | -7.8105E+01 | 4.0469E+01 | 0 |
| 6 | -84.382 | -4.3189E+00 | 3.2435E+01 | -1.9177E+02 | 7.6004E+02 | -1.9307E+03 | 2.7528E+03 | -1.6232E+03 |
| 7 | -14.82 | -9.54E-01 | 2.6419E+00 | -5.9709E+00 | 8.5857E+00 | -7.5425E+00 | 3.5833E+00 | -6.4767E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
