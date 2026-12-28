# Miniature camera lens, 6 elements, 4.83 mm, f/2.2

- lens: US9316811B2/embodiment-3
- source: US9316811B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 2.2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.83 mm at f/2.2, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.339 | air | stop |
| 2 | 1.785 | 0.791 | 1.542 / 62.9 | element 1, asphere |
| 3 | infinity | 0.051 | air | asphere |
| 4 | -4.817 | 0.25 | 1.614 / 25.6 | element 2, asphere |
| 5 | -89.145 | 0.293 | air | asphere |
| 6 | 5.908 | 0.342 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.79 | 0.38 | air | asphere |
| 8 | -8.449 | 0.34 | 1.634 / 23.8 | element 4, asphere |
| 9 | -4.898 | 0.228 | air | asphere |
| 10 | -19.291 | 0.741 | 1.583 / 30.2 | element 5, asphere |
| 11 | 4.823 | 0.193 | air | asphere |
| 12 | 2.59 | 0.963 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.152 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.032213 | -3.7484E-03 | -1.2366E-02 | 3.498E-02 | -6.5342E-02 | 5.1076E-02 | -1.8011E-02 | 6.3836E-05 |
| 3 | -90 | -8.278E-02 | 1.3448E-01 | -1.9148E-01 | 2.0254E-01 | -1.4376E-01 | 3.915E-02 | -2.4284E-05 |
| 4 | -87.442 | -1.2063E-01 | 3.5562E-01 | -5.326E-01 | 5.3827E-01 | -3.0973E-01 | 7.3045E-02 | -4.8693E-05 |
| 5 | -1 | 2.9102E-02 | 5.1022E-02 | 2.3829E-02 | -1.5043E-01 | 1.8139E-01 | -6.4338E-02 | 4.2676E-06 |
| 6 | -64.905 | -5.6106E-02 | -6.3646E-02 | 1.7648E-01 | -2.7542E-01 | 2.2466E-01 | -6.1189E-02 | 1.0878E-05 |
| 7 | 0.38823 | -5.5316E-02 | -5.7367E-02 | 1.7934E-01 | -3.4955E-01 | 3.7429E-01 | -2.0194E-01 | 4.6556E-02 |
| 8 | -0.68399 | 1.3533E-03 | 4.3848E-02 | -1.0208E-01 | 5.8869E-02 | -1.4059E-02 | -4.1136E-04 | 2.2488E-11 |
| 9 | 4.0834 | 3.207E-02 | -2.2431E-02 | -1.8953E-02 | 1.154E-02 | -1.5302E-03 | 5.2927E-06 | 1.4692E-06 |
| 10 | -32.76 | 4.2013E-02 | -1.1475E-01 | 7.5519E-02 | -4.5883E-02 | 1.559E-02 | -2.1431E-03 | 9.8086E-05 |
| 11 | -37.7 | -1.4141E-03 | -6.4857E-03 | 1.1997E-04 | 3.5938E-04 | -5.296E-05 | 1.4337E-06 | 6.1775E-08 |
| 12 | -2.5217 | -1.4107E-01 | 6.3037E-02 | -1.8397E-02 | 3.4199E-03 | -3.8001E-04 | 2.2951E-05 | -5.8161E-07 |
| 13 | -1.1626 | -1.0722E-01 | 3.5611E-02 | -9.6073E-03 | 1.7203E-03 | -1.8819E-04 | 1.1208E-05 | -2.7566E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.3 | mm | 0.0664 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 73.58 | mm | 0.589 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.72 | mm | 0.142 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.54 | mm | 0.0523 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -102.02 | mm | 0.816 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
