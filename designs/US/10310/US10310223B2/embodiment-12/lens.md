# Miniature camera lens, 6 elements, 8.99 mm, f/2.05

- lens: US10310223B2/embodiment-12
- source: US10310223B2
- example: Embodiment 12, TABLE-US-00044 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.99
- f_number: 2.05
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.99 mm at f/2.05, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.85 | air | stop |
| 2 | 3.196 | 1.6 | 1.544 / 55.9 | element 1, asphere |
| 3 | -11.877 | 0.141 | air | asphere |
| 4 | -4.104 | 0.4 | 1.639 / 23.3 | element 2, asphere |
| 5 | 12.144 | 0.505 | air | asphere |
| 6 | 1.963 | 0.709 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.225 | 2.155 | air | asphere |
| 8 | -1.308 | 0.5 | 1.639 / 23.3 | element 4, asphere |
| 9 | -1.875 | 0.1 | air | asphere |
| 10 | 7.916 | 0.812 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.229 | 0.419 | air | asphere |
| 12 | -3.021 | 0.983 | 1.515 / 56.5 | element 6, asphere |
| 13 | -10.066 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.859 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.092116 | 3.0646E-04 | -6.1711E-05 | 0 | 0 | 0 | 0 |
| 3 | 22.242 | 1.2768E-02 | -9.0967E-04 | -1.7983E-04 | 4.0513E-05 | 0 | 0 |
| 4 | -22.41 | 2.6269E-02 | -4.1586E-03 | 1.5079E-04 | 1.9392E-05 | 0 | 0 |
| 5 | -50.774 | 3.2729E-02 | -2.3266E-03 | 1.5746E-04 | -6.1928E-05 | 1.6018E-05 | 0 |
| 6 | -3.569 | 1.3057E-02 | -7.8569E-04 | 2.4389E-04 | -1.5484E-04 | 1.6476E-05 | 0 |
| 7 | -1.1116 | -1.6668E-02 | 1.5712E-03 | 4.31E-04 | -5.7035E-04 | 7.902E-05 | 0 |
| 8 | -2.8738 | -5.0856E-02 | 2.2352E-02 | -1.1795E-02 | 3.3245E-03 | -3.0698E-04 | 0 |
| 9 | -4.7512 | -4.5909E-02 | 2.2003E-02 | -8.6563E-03 | 2.0331E-03 | -1.8002E-04 | 5.1313E-06 |
| 10 | 8.2974 | -3.4282E-02 | 9.6734E-03 | -2.7354E-03 | 3.3692E-04 | -1.5209E-05 | 0 |
| 11 | 0.15687 | 3.2353E-02 | 1.3218E-03 | -1.5282E-03 | 1.9805E-04 | -7.5355E-06 | 0 |
| 12 | -0.71699 | 7.7633E-02 | -1.6924E-02 | 2.7254E-03 | -3.0249E-04 | 1.9304E-05 | -5.0715E-07 |
| 13 | 8.287 | 2.2151E-02 | -7.3593E-03 | 1.3807E-03 | -1.4232E-04 | 6.8176E-06 | -8.2786E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.99 | mm | 0.036 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.81 | mm | 0.0385 | printed | TABLE-US-00044 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00044 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.18 | mm | 0.0974 | printed | TABLE-US-00044 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.31 | mm | 0.0825 | printed | TABLE-US-00044 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00044 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.8 | mm | 0.0704 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
