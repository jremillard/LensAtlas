# Camera lens, 5 elements, 10.11 mm, f/1.95

- lens: US9341820B2/embodiment-4
- source: US9341820B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.11
- f_number: 1.95
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.11 mm at f/1.95, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.385 | 2.361 | 1.544 / 55.9 | element 1, asphere |
| 2 | -16.427 | 0.543 | air | asphere |
| 3 | infinity | 0.561 | air | stop |
| 4 | -2.174 | 0.6 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.789 | 0.105 | air | asphere |
| 6 | 3.265 | 0.738 | 1.639 / 23.5 | element 3, asphere |
| 7 | -14.998 | 0.05 | air | asphere |
| 8 | 2.596 | 1.034 | 1.544 / 55.9 | element 4, asphere |
| 9 | 25.969 | 0.194 | air | asphere |
| 10 | -8.17 | 0.615 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.955 | 0.5 | air | asphere |
| 12 | infinity | 5.5 | 1.517 / 64.2 |  |
| 13 | infinity | 0.628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60042 | 5.9943E-04 | -5.3523E-05 | 1.3462E-05 | -7.6268E-06 | 1.0837E-06 | -7.4673E-08 | 0 |
| 2 | 18.67 | 6.4884E-03 | -1.4506E-03 | 1.1847E-04 | -1.3374E-06 | -1.4656E-06 | 1.1476E-07 | 0 |
| 4 | -7.9811 | 1.7403E-02 | -1.1231E-02 | 4.6601E-03 | -1.2573E-03 | 2.0449E-04 | -1.8262E-05 | 6.7279E-07 |
| 5 | -1.2564 | -4.3331E-02 | 4.9297E-03 | -3.3297E-04 | 0 | 0 | 0 | 0 |
| 6 | -4.4191 | -8.7347E-02 | 1.7841E-02 | -1.3101E-03 | 0 | 0 | 0 | 0 |
| 7 | -12.39 | -3.7665E-02 | 1.9182E-02 | -6.2046E-03 | 1.6589E-03 | -2.7381E-04 | 2.4736E-05 | -9.6266E-07 |
| 8 | -10.948 | 1.4321E-02 | 4.2552E-03 | -5.3919E-03 | 2.1673E-03 | -5.5995E-04 | 7.8974E-05 | -4.3616E-06 |
| 9 | 20 | -1.5038E-02 | 1.148E-02 | -5.539E-03 | 3.1606E-03 | -1.1206E-03 | 1.8783E-04 | -1.1723E-05 |
| 10 | 5.8004 | -5.6296E-03 | 1.6189E-02 | -9.0573E-03 | 4.2098E-03 | -1.1645E-03 | 1.6479E-04 | -9.2173E-06 |
| 11 | -90 | 2.0031E-02 | -4.7042E-03 | 2.8878E-04 | 1.2103E-04 | -2.4192E-05 | 1.3037E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.11 | mm | 0.0404 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.63 | mm | 0.053 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.26 | mm | 0.0341 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
