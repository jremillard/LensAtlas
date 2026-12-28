# Miniature camera lens, 5 elements, 6.05 mm, f/2.8

- lens: US9606325B2/embodiment-9
- source: US9606325B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.05
- f_number: 2.8
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.05 mm at f/2.8, with a half field of 20.3 degrees.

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
- Half field: 20.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.714 | 0.833 | 1.535 / 55.7 | element 1, asphere |
| 2 | -6.484 | 0.075 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 15.406 | 0.38 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.539 | 0.259 | air | asphere |
| 6 | -5.437 | 0.25 | 1.65 / 21.4 | element 3, asphere |
| 7 | 11.689 | 1.195 | air | asphere |
| 8 | -5.089 | 0.911 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.69 | 0.575 | air | asphere |
| 10 | 11.289 | 0.444 | 1.535 / 55.7 | element 5, asphere |
| 11 | 2.11 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.27605 | 9.5262E-03 | 7.5548E-03 | -1.1387E-02 | 1.0479E-02 | -1.4643E-03 | 0 |
| 2 | 13.135 | 8.6937E-02 | -1.4717E-01 | 2.2263E-01 | -1.462E-01 | 3.5454E-02 | -5.9999E-05 |
| 4 | -18.636 | 4.3631E-02 | -1.5078E-01 | 3.1981E-01 | -2.3587E-01 | 4.9284E-02 | 0 |
| 5 | -3.324 | 3.6441E-03 | 5.8889E-02 | -1.3967E-01 | 5.6494E-01 | -3.523E-01 | 0 |
| 6 | 26.897 | 8.4031E-02 | -1.7106E-02 | 4.3798E-03 | 3.2081E-01 | -2.2061E-01 | 0 |
| 7 | 25.832 | 9.8015E-02 | 1.4764E-02 | -1.9119E-02 | 1.1567E-01 | -1.0607E-01 | 0 |
| 8 | 11.06 | -8.4686E-03 | -3.6163E-02 | 1.9175E-02 | -4.1671E-03 | 1.5186E-03 | 0 |
| 9 | -0.23676 | 8.7891E-03 | -3.7728E-02 | 2.5847E-02 | -9.8083E-03 | 1.4459E-03 | 0 |
| 10 | 7.8666 | -1.5289E-01 | 2.6113E-02 | 1.6929E-02 | -8.4995E-03 | 1.1118E-03 | 0 |
| 11 | -0.61097 | -1.9384E-01 | 7.815E-02 | -2.4219E-02 | 5.4231E-03 | -8.188E-04 | 5.8683E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.05 | mm | 0.0242 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.73 | mm | 0.0378 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
