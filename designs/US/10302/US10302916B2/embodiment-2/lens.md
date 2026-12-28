# Miniature camera lens, 4 elements, 3.37 mm, f/1.45

- lens: US10302916B2/embodiment-2
- source: US10302916B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 1.45
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
system, image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces.
The focal length is 3.37 mm at f/1.45, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.151 | air | stop |
| 2 | 2.876 | 0.84 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.196 | 0.089 | air | asphere |
| 4 | infinity | 0.326 | air |  |
| 5 | -7.058 | 0.29 | 1.671 / 19.5 | element 2, asphere |
| 6 | -236.977 | 0.551 | air | asphere |
| 7 | -0.995 | 0.515 | 1.544 / 55.9 | element 3, asphere |
| 8 | -1.163 | -0.487 | air | asphere |
| 9 | infinity | 0.522 | air |  |
| 10 | 1.261 | 0.908 | 1.544 / 55.9 | element 4, asphere |
| 11 | 1.461 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.0135 | 3.9439E-02 | -3.5466E-02 | -5.0579E-03 | 1.5939E-02 | -1.0609E-02 | 0 | 0 |
| 3 | 1.4874 | -2.1196E-02 | -4.9379E-02 | 2.4276E-02 | -9.8459E-03 | 1.0371E-03 | 0 | 0 |
| 5 | -1.9209 | 6.1921E-02 | -3.087E-01 | 3.6381E-01 | -3.0144E-01 | 1.3683E-01 | -2.2936E-02 | 0 |
| 6 | -90 | 1.2207E-01 | -2.1158E-01 | 9.7946E-02 | 5.6216E-02 | -1.114E-01 | 5.6085E-02 | -9.2753E-03 |
| 7 | -0.99543 | 5.2059E-01 | -7.2529E-01 | 6.4258E-01 | -3.1645E-01 | 8.5507E-02 | -1.0326E-02 | 1.6439E-04 |
| 8 | -0.54461 | 1.6714E-01 | -3.3943E-01 | 5.5232E-01 | -5.5717E-01 | 3.3665E-01 | -1.011E-01 | 1.1588E-02 |
| 10 | -1.7408 | -1.5583E-01 | 8.7896E-02 | -3.2296E-02 | 6.1372E-03 | -1.0498E-05 | -1.7895E-04 | 1.8397E-05 |
| 11 | -1.5548 | -1.3597E-01 | 6.5613E-02 | -2.6366E-02 | 6.8237E-03 | -9.6876E-04 | 6.2172E-05 | -1.1876E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.85 | mm | 0.0868 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 160.09 | mm | 1.28 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 158.145): element 3 is a weak meniscus; its printed
  focal length is very sensitive to the 3-4 figure rounding of radii, thickness and index.
