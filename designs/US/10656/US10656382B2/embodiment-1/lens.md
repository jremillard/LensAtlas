# Wide-angle lens, 5 elements, 1.51 mm, f/2.05

- lens: US10656382B2/embodiment-1
- source: US10656382B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 2.05
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.51 mm at f/2.05, with a half field of 53.5 degrees.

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
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.44 | 0.528 | 1.544 / 56 | element 1, asphere |
| 2 | 1.687 | 0.559 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 4.433 | 0.718 | 1.544 / 56 | element 2, asphere |
| 5 | -0.966 | 0.03 | air | asphere |
| 6 | 2.899 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.341 | 0.161 | air | asphere |
| 8 | -82.165 | 1.107 | 1.544 / 56 | element 4, asphere |
| 9 | -0.782 | 0.035 | air | asphere |
| 10 | 1.193 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 11 | 0.564 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 2.7889E-01 | -2.0466E-01 | 1.4844E-01 | -5.8969E-02 | 7.6045E-03 | 0 | 0 |
| 2 | -7.9054 | 8.7801E-01 | -4.4075E-01 | 1.0292E+00 | 0 | 0 | 0 | 0 |
| 4 | -16.984 | -2.7662E-02 | -5.3521E-01 | 1.5938E+00 | -5.8842E+00 | 0 | 0 | 0 |
| 5 | -1.8483 | -1.9978E-01 | 2.7142E-01 | -1.9106E+00 | 3.3692E+00 | -3.7057E+00 | 0 | 0 |
| 6 | -44.591 | -2.9165E-01 | 3.8186E-01 | -6.7685E-01 | 4.1697E-01 | -2.3713E-01 | 0 | 0 |
| 7 | -5.6444 | -2.3033E-01 | 3.4341E-01 | -3.6834E-01 | 1.7266E-01 | -4.2467E-02 | 0 | 0 |
| 8 | -88.543 | 2.5626E-01 | -6.1306E-01 | 1.0614E+00 | -1.0921E+00 | 6.1182E-01 | -1.4104E-01 | 0 |
| 9 | -1.4101 | -2.8162E-01 | 1.8935E+00 | -5.3484E+00 | 8.3381E+00 | -7.3425E+00 | 3.4194E+00 | -6.4937E-01 |
| 10 | -15.074 | -7.6094E-01 | 6.7423E-01 | -5.7212E-01 | 5.9595E-01 | -5.3249E-01 | 2.3629E-01 | -3.7446E-02 |
| 11 | -4.1486 | -6.7171E-01 | 7.7357E-01 | -5.8093E-01 | 2.8904E-01 | -9.4106E-02 | 1.7761E-02 | -1.4443E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.34 | mm | 0.0267 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
