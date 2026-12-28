# Miniature camera lens, 5 elements, 4.24 mm, f/2.05

- lens: US9151931B1/embodiment-6
- source: US9151931B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.05
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.24 mm at f/2.05, with a half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.388 | air | stop |
| 2 | 1.639 | 0.598 | 1.544 / 55.9 | element 1, asphere |
| 3 | -18.301 | 0.085 | air | asphere |
| 4 | 5.992 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.807 | 0.62 | air | asphere |
| 6 | -16.013 | 1.058 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.721 | 0.24 | air | asphere |
| 8 | 2.115 | 0.421 | 1.544 / 55.9 | element 4, asphere |
| 9 | 25 | 0.632 | air | asphere |
| 10 | -2.259 | 0.35 | 1.535 / 55.7 | element 5, asphere |
| 11 | 4.897 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.26436 | -9.7662E-03 | 8.1544E-02 | -3.2013E-01 | 7.1807E-01 | -8.8369E-01 | 5.6974E-01 | -1.4886E-01 |
| 3 | 0.013743 | 3.0763E-02 | -1.304E-02 | 8.4236E-02 | -1.189E-01 | -2.1946E-02 | 1.5519E-01 | -8.8257E-02 |
| 4 | -1 | -6.4787E-02 | 9.3901E-02 | -1.9116E-02 | -9.502E-02 | -1.955E-02 | 1.9113E-01 | -1.2617E-01 |
| 5 | -1.776 | -3.4345E-02 | 1.3652E-01 | -6.938E-02 | -2.3388E-02 | 8.7259E-02 | -1.9301E-02 | -1.9914E-02 |
| 6 | 27.613 | -6.9612E-02 | 8.264E-02 | -2.5158E-01 | 4.1579E-01 | -4.0597E-01 | 2.111E-01 | -4.1689E-02 |
| 7 | 17.358 | -2.4972E-01 | 1.7834E-01 | -1.449E-01 | 8.7724E-02 | -3.3969E-02 | 6.5146E-03 | -3.787E-04 |
| 8 | -8.6666 | -6.3616E-02 | 4.7688E-02 | -9.1114E-02 | 6.4138E-02 | -2.8848E-02 | 7.653E-03 | -8.3801E-04 |
| 9 | 18.227 | 6.7931E-02 | -2.2074E-02 | -2.3522E-02 | 1.9045E-02 | -5.677E-03 | 7.861E-04 | -4.2205E-05 |
| 10 | -0.23084 | -6.3672E-02 | 5.347E-02 | 3.1224E-03 | -7.7847E-03 | 2.1868E-03 | -2.6193E-04 | 1.2088E-05 |
| 11 | 2.5395 | -1.0223E-01 | 3.9647E-02 | -1.0689E-02 | 9.8763E-04 | 1.5526E-04 | -3.7033E-05 | 1.9256E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.49 | mm | 0.268 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
