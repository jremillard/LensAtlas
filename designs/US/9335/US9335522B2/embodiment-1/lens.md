# Wide-angle lens, 6 elements, 3.47 mm, f/2

- lens: US9335522B2/embodiment-1
- source: US9335522B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.47 mm at f/2, with a half field of 46.5 degrees.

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
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 3.166 | 0.387 | 1.535 / 55.7 | element 1, asphere |
| 3 | 10.223 | 0.114 | air | asphere |
| 4 | 3.294 | 0.299 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.945 | 0.278 | air | asphere |
| 6 | 28.466 | 0.511 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.187 | 0.32 | air | asphere |
| 8 | -0.961 | 0.308 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.952 | 0.05 | air | asphere |
| 10 | 2.34 | 0.988 | 1.53 / 55.8 | element 5, asphere |
| 11 | -4.992 | 0.064 | air | asphere |
| 12 | 1.14 | 0.637 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.933 | 0.9 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1137 | -2.9165E-02 | -1.2874E-02 | -2.2034E-02 | -1.9965E-02 | 0 | 0 | 0 |
| 3 | -27.433 | -1.1043E-01 | -1.0301E-02 | -2.7759E-02 | -2.0689E-03 | 0 | 0 | 0 |
| 4 | -9.6562 | -9.3525E-02 | 3.2873E-03 | -4.6235E-02 | 2.3713E-02 | 1.0951E-08 | 0 | 0 |
| 5 | -1.1618 | -7.1604E-02 | -1.8194E-02 | -3.0644E-02 | 3.1673E-02 | -1.4089E-02 | 0 | 0 |
| 6 | 21.387 | -5.4285E-02 | -4.467E-02 | 6.4197E-02 | -1.1852E-01 | 8.0391E-02 | -1.9852E-02 | 0 |
| 7 | 1.194 | -1.1556E-02 | -4.1511E-02 | 3.0992E-02 | -2.5919E-02 | 5.1838E-04 | 3.8679E-03 | 0 |
| 8 | -1.3774 | 2.17E-01 | -2.8958E-01 | 2.9546E-01 | -2.0388E-01 | 7.879E-02 | -1.1806E-02 | 0 |
| 9 | -1.0102 | -1.1563E-02 | 1.4986E-02 | -1.165E-02 | 8.0514E-03 | -2.0137E-03 | 2.6949E-04 | 0 |
| 10 | -12.557 | 3.3795E-02 | -1.2575E-02 | 4.2777E-04 | 1.5253E-04 | -1.4303E-05 | -1.9388E-07 | 0 |
| 11 | 0.10488 | 1.1467E-01 | -3.6882E-02 | 4.8656E-03 | -1.5172E-04 | -2.2765E-05 | 1.477E-06 | 0 |
| 12 | -3.0593 | -1.0161E-02 | -1.6726E-02 | 2.9674E-03 | 1.9611E-04 | -9.0837E-05 | 8.2404E-06 | -2.4714E-07 |
| 13 | -2.8319 | -8.6363E-03 | -1.2822E-02 | 4.3598E-03 | -6.9063E-04 | 5.8808E-05 | -2.5867E-06 | 4.6249E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.41 | mm | 0.0673 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.56 | mm | 0.252 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 114.63 | mm | 0.917 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 112.14): nearly powerless last element, so its printed
  focal length is very sensitive to rounding; 114.63 vs 112.1.
