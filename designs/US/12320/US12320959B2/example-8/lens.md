# Miniature camera lens, 5 elements, 2.44 mm, f/1.31

- lens: US12320959B2/example-8
- source: US12320959B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 1.31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.44 mm at f/1.31.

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
- Field: image heights up to 2.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.7128 | 0.4203 | 1.62 / 23.5 | 1 in the patent, element 1, asphere |
| 3 | 4.3151 | 0.2421 | air | 2 in the patent, asphere |
| 4 | -10.5328 | 0.22 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -21.8161 | 0.2235 | air | 4 in the patent, asphere |
| 6 | 3.815 | 0.3549 | 1.63 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 186.6171 | 0.2448 | air | 6 in the patent, asphere |
| 8 | -1.3411 | 0.6649 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -0.9309 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.4358 | 0.4867 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 0.8085 | 0.5397 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.2631 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.856 | 4.1807E-02 | -1.742E-01 | 1.4739E+00 | -7.9201E+00 | 2.455E+01 | -4.6021E+01 | 5.0992E+01 |
| 3 | -95.5881 | 8.3557E-02 | -1.0861E-01 | -8.8599E-01 | 3.9136E+00 | -9.0083E+00 | 1.1649E+01 | -8.424E+00 |
| 4 | 92.6518 | -8.8237E-02 | 2.8567E-01 | -1.8629E+00 | 6.671E+00 | -1.4156E+01 | 1.7163E+01 | -1.0355E+01 |
| 5 | 99 | -1.027E-01 | -3.1769E-01 | 2.2082E+00 | -8.1708E+00 | 1.8599E+01 | -2.7081E+01 | 2.5023E+01 |
| 6 | -20.7715 | -1.9392E-01 | 2.6257E-01 | -1.7946E+00 | 3.2506E+00 | -2.2397E-01 | -1.0697E+01 | 1.8981E+01 |
| 7 | 99 | -8.9316E-02 | -1.094E-01 | 2.3223E-02 | -8.2737E-01 | 3.3257E+00 | -6.4237E+00 | 7.0423E+00 |
| 8 | 0.0215 | 1.8882E-01 | -4.2578E-01 | 6.5587E-01 | -2.9415E-01 | -1.1617E+00 | 3.1387E+00 | -3.1921E+00 |
| 9 | -1.8511 | 3.6555E-02 | -1.6761E-01 | -1.2263E-01 | 1.0845E+00 | -2.2584E+00 | 2.5792E+00 | -1.7006E+00 |
| 10 | -0.6412 | -2.4852E-01 | 2.5324E-02 | 1.3625E-01 | -2.2415E-01 | 1.9181E-01 | -1.0287E-01 | 3.4777E-02 |
| 11 | -3.6464 | -9.1897E-02 | 5.6253E-02 | -3.031E-02 | 8.4717E-03 | 3.642E-04 | -1.0467E-03 | 2.9426E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.0801E+01 | 7.8096E+00 |
| 3 | 3.1614E+00 | -4.7336E-01 |
| 4 | 1.9415E+00 | 3.6647E-01 |
| 5 | -1.3444E+01 | 3.1745E+00 |
| 6 | -1.3501E+01 | 3.6013E+00 |
| 7 | -3.9764E+00 | 8.8828E-01 |
| 8 | 1.4851E+00 | -2.6454E-01 |
| 9 | 6.0135E-01 | -8.7623E-02 |
| 10 | -6.6921E-03 | 5.5184E-04 |
| 11 | -3.0191E-05 | 6.7302E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.4 | mm | 0.259 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.14 | mm | 0.0491 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, aspheric
  terms.
- Field: the plots of the patent are labelled up to this height.
