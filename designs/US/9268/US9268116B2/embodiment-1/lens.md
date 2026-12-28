# Miniature camera lens, 6 elements, 3.71 mm, f/2.23

- lens: US9268116B2/embodiment-1
- source: US9268116B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.23
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.71 mm at f/2.23, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.224 | air | stop |
| 2 | 1.473 | 0.514 | 1.544 / 55.9 | element 1, asphere |
| 3 | -34.9 | 0.078 | air | asphere |
| 4 | -4.004 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -73.655 | 0.371 | air | asphere |
| 6 | 12.611 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 6.039 | 0.117 | air | asphere |
| 8 | -3.801 | 0.338 | 1.544 / 55.9 | element 4, asphere |
| 9 | -7.943 | 0.05 | air | asphere |
| 10 | -88.815 | 0.763 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.087 | 0.306 | air | asphere |
| 12 | -4.704 | 0.476 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.32 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.8338 | 1.4216E-01 | -8.1062E-02 | 2.1141E-01 | -6.9134E-01 | 9.1718E-01 | -5.3981E-01 |
| 3 | -1 | -6.7182E-02 | 1.047E-01 | -8.9736E-02 | -3.7516E-01 | 6.444E-01 | -3.1414E-01 |
| 4 | -29.113 | -2.9974E-02 | 1.7401E-01 | 2.1078E-01 | -1.3132E+00 | 1.8768E+00 | -7.9026E-01 |
| 5 | -1 | 1.6148E-02 | 1.5683E-01 | -1.5522E-01 | -7.6187E-02 | 1.9346E-01 | -5.433E-02 |
| 6 | -30 | -4.0944E-01 | 5.6034E-02 | -3.9432E-01 | 7.0026E-01 | -3.4024E-01 | 2.9807E-10 |
| 7 | -30 | -2.5971E-01 | -4.5719E-02 | 9.6953E-02 | 7.7114E-02 | -2.4413E-02 | 0 |
| 8 | 1.2152 | 1.2443E-02 | 1.7061E-02 | 1.1957E-02 | -2.3175E-03 | 3.4728E-03 | -1.0347E-03 |
| 9 | -21.714 | -3.2285E-02 | -2.9268E-02 | -5.3633E-03 | 4.4995E-03 | 4.8113E-03 | 9.1697E-04 |
| 10 | 0 | 5.6027E-02 | -2.6903E-03 | -1.2799E-01 | 1.3447E-01 | -6.4131E-02 | 1.2067E-02 |
| 11 | -4.6442 | -3.6485E-02 | 1.647E-01 | -1.1043E-01 | 3.2565E-02 | -4.5561E-03 | 2.2699E-04 |
| 12 | -27.577 | -3.81E-02 | -2.6604E-02 | 2.5484E-02 | -7.4111E-03 | 9.5762E-04 | -4.5791E-05 |
| 13 | -8.0744 | -6.311E-02 | 2.1789E-02 | -6.6809E-03 | 1.323E-03 | -1.6652E-04 | 9.9818E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.63 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.37 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.79 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
