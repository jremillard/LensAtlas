# Camera lens, 4 elements, 15.22 mm, f/3

- lens: US12541080B2/embodiment-6
- source: US12541080B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.22
- f_number: 3
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein a
total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 15.22 mm at f/3, with a half field of 12 degrees.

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
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1621 | 2.2 | 1.545 / 56.1 | element 1, asphere |
| 2 | -22.7067 | 0.261 | air | asphere |
| 3 | infinity | 0.383 | air | stop |
| 4 | -3.0055 | 1.036 | 1.653 / 21 | element 2, asphere |
| 5 | 18.2063 | 0.267 | air | asphere |
| 6 | 3.2907 | 0.678 | 1.71 / 15.5 | element 3, asphere |
| 7 | 4.7509 | 0.347 | air | asphere |
| 8 | 4.1986 | 0.976 | 1.614 / 26 | element 4, asphere |
| 9 | 6.4267 | 6.411 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 2.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.114459 | 3.9388455E-05 | -1.0110606E-05 | 2.1577412E-06 | -2.9621385E-06 | 4.1139536E-07 | -3.2829582E-08 | 0 |
| 2 | 0 | 8.6229294E-03 | -1.2055211E-03 | 1.0446734E-04 | -1.523343E-05 | 3.712157E-06 | -7.5169373E-07 | 5.1227824E-08 |
| 4 | -10.2142 | 1.2008931E-02 | -2.9241103E-03 | 4.4949492E-04 | -2.2819498E-05 | -3.4951239E-06 | 2.4354269E-07 | 1.6591626E-08 |
| 5 | -97.9783 | 7.9340615E-03 | -2.5717772E-03 | -3.0911392E-05 | 1.7825347E-04 | -4.9460866E-05 | 5.618485E-06 | -2.4057788E-07 |
| 6 | -8.26516 | -1.7129533E-02 | 7.0909635E-03 | -1.9917861E-03 | 3.0999295E-04 | -2.0306211E-05 | 2.157279E-06 | -2.9628949E-07 |
| 7 | -17.9269 | -3.4422236E-02 | 1.6403402E-02 | -4.5839967E-03 | 6.0946039E-04 | 1.5850244E-05 | -1.1889528E-05 | 1.135514E-06 |
| 8 | -0.391306 | -5.2014542E-02 | 1.0774926E-02 | -1.8645883E-03 | -3.7294053E-04 | 2.1446729E-04 | -3.2764731E-05 | 1.6771406E-06 |
| 9 | -2.09956 | -1.7052587E-02 | 3.7278449E-04 | 2.643552E-04 | -1.9731261E-04 | 6.2029657E-05 | -8.9999299E-06 | 4.8171017E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.22 | mm | 0.0609 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.65 | mm | 0.0532 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.64 | mm | 0.101 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.91 | mm | 0.135 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
