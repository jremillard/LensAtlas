# Miniature camera lens, 5 elements, 2.81 mm, f/1.95

- lens: US9411134B1/embodiment-4
- source: US9411134B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 1.95
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.81 mm at f/1.95, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.164 | air | stop |
| 2 | 1.201 | 0.24 | 1.6 / 60 | element 1, asphere |
| 3 | 1.069 | 0.17 | air | asphere |
| 4 | 1.754 | 0.48 | 1.6 / 60 | element 2, asphere |
| 5 | -2.501 | 0.03 | air | asphere |
| 6 | 3.834 | 0.24 | 1.62 / 30 | element 3, asphere |
| 7 | 1.233 | 0.294 | air | asphere |
| 8 | -6.519 | 0.462 | 1.535 / 55.7 | element 4, asphere |
| 9 | 10.328 | 0.184 | air | asphere |
| 10 | 1.044 | 0.749 | 1.6 / 60 | element 5, asphere |
| 11 | 1.33 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.1849 | 2.4324E-02 | -9.7119E-03 | -5.3454E-01 | 1.2302E+00 | -2.0921E+00 | 2.063E+00 | -1.1526E+00 |
| 3 | -3.7931 | 4.9079E-02 | -2.1026E-01 | -1.4743E-01 | 7.8287E-02 | -2.2311E-01 | 0 | 0 |
| 4 | -2.9015 | -3.1555E-02 | 1.4689E-02 | -1.5293E-01 | 2.0792E-01 | 3.1808E-01 | -6.3274E-01 | 0 |
| 5 | -80.808 | -4.7517E-01 | 1.5643E+00 | -3.6692E+00 | 3.8597E+00 | 3.003E+00 | -8.5497E+00 | 4.1434E+00 |
| 6 | -1 | -2.1844E-01 | -9.1888E-02 | 8.0042E-01 | -3.5121E+00 | 9.4048E+00 | -1.1046E+01 | 4.4894E+00 |
| 7 | -7.0079 | 7.9404E-02 | -2.954E-02 | -5.1235E-01 | 1.2125E+00 | -1.1093E+00 | 2.956E-01 | 6.6376E-02 |
| 8 | -88.997 | -2.2017E-01 | 1.0748E+00 | -2.9007E+00 | 6.3265E+00 | -8.263E+00 | 5.5284E+00 | -1.4761E+00 |
| 9 | -1 | -1.4658E+00 | 4E+00 | -7.7043E+00 | 1.0097E+01 | -7.5769E+00 | 2.9103E+00 | -4.4606E-01 |
| 10 | -7.7593 | -5.6243E-01 | 5.8782E-01 | -5.0757E-01 | 3.8017E-01 | -1.8299E-01 | 4.7252E-02 | -5.0317E-03 |
| 11 | -2.9132 | -3.0873E-01 | 2.3923E-01 | -1.5123E-01 | 6.7354E-02 | -1.9512E-02 | 3.2974E-03 | -2.4471E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -51.73 | mm | 0.414 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.04 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.4 | mm | 0.0592 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -50.9472): very weak meniscus element (printed -51.73,
  calc -50.95); rounded table values.
