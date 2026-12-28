# Miniature camera lens, 5 elements, 6.86 mm, f/2.82

- lens: US9864171B2/embodiment-10
- source: US9864171B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.86
- f_number: 2.82
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.86 mm at f/2.82, with a half field of 23.3 degrees.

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
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.608 | air | stop |
| 2 | 1.55 | 0.903 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.929 | 0.183 | air | asphere |
| 4 | 82.522 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.945 | 0.6 | air | asphere |
| 6 | 8.038 | 0.27 | 1.639 / 23.5 | element 3, asphere |
| 7 | 9.492 | 1.533 | air | asphere |
| 8 | -7.93 | 0.33 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.987 | 0.081 | air | asphere |
| 10 | 8.899 | 0.94 | 1.639 / 23.5 | element 5, asphere |
| 11 | -82.648 | -0.15 | air | asphere |
| 12 | infinity | 0.45 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10244 | 6.5087E-03 | -4.2026E-03 | 1.4346E-02 | -1.0901E-02 | 5.3153E-03 | 0 | 0 |
| 3 | -20.146 | -2.824E-02 | -9.7357E-03 | 2.0707E-01 | -3.3161E-01 | 2.3561E-01 | -6.7356E-02 | 0 |
| 4 | -90 | -1.0656E-01 | 1.9393E-01 | 1.2249E-01 | -5.4978E-01 | 4.9937E-01 | -1.6503E-01 | 0 |
| 5 | -0.68961 | -4.2064E-02 | 2.7004E-01 | -7.5688E-02 | -1.2818E-01 | 9.2276E-02 | 0 | 0 |
| 6 | 31.659 | -8.4454E-04 | 6.0102E-02 | 1.2901E-01 | -2.3167E-01 | 1.5188E-01 | -4.1137E-02 | 0 |
| 7 | 61.82 | 1.2491E-02 | 6.6204E-02 | 6.8213E-02 | -1.2032E-01 | 8.5367E-02 | -3.0779E-02 | 0 |
| 8 | -3.6426 | -1.5183E-01 | -2.6433E-02 | 8.1244E-02 | -3.5861E-02 | 3.0168E-03 | 1.6298E-03 | -3.1082E-04 |
| 9 | -0.50041 | -1.8485E-01 | 4.257E-02 | 3.1215E-02 | -2.7505E-02 | 8.8682E-03 | -1.3744E-03 | 8.4948E-05 |
| 10 | 0.058973 | -9.4065E-02 | 9.4456E-02 | -4.8005E-02 | 1.3889E-02 | -2.3808E-03 | 2.2194E-04 | -8.6768E-06 |
| 11 | -89.999 | -9.884E-02 | 7.8507E-02 | -3.2882E-02 | 8.0008E-03 | -1.1654E-03 | 9.3439E-05 | -3.1703E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.86 | mm | 0.0274 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 76.61 | mm | 0.613 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.62 | mm | 0.101 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
