# Miniature camera lens, 4 elements, 2.62 mm, f/2.45

- lens: US9042037B2/embodiment-4
- source: US9042037B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.45
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.62 mm at f/2.45, with a half field
of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.139 | air | stop |
| 2 | 1.579 | 0.594 | 1.535 / 55.7 | element 1, asphere |
| 3 | -87.225 | 0.345 | air | asphere |
| 4 | 48.682 | 0.332 | 1.65 / 21.4 | element 2, asphere |
| 5 | -113.842 | 0.114 | air | asphere |
| 6 | -1.573 | 0.497 | 1.535 / 55.7 | element 3, asphere |
| 7 | -1.637 | 0.177 | air | asphere |
| 8 | 1.042 | 0.591 | 1.491 / 58 | element 4, asphere |
| 9 | 0.723 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.1647 | 4.44E-02 | -1.0557E-01 | -4.7E-01 | 1.016E+00 | -1.5809E+00 | -2.3208E-01 | -2.8356E-01 |
| 3 | 99 | -2.7784E-01 | -2.6018E-01 | 1.338E-01 | 2.415E-02 | -3.9197E-01 | 7.3838E-01 | -8.7603E-01 |
| 4 | -99 | -3.5431E-01 | -6.1304E-01 | -1.0798E+00 | 7.4137E+00 | -7.1238E+00 | -9.5857E-01 | 2.7269E+00 |
| 5 | -99 | 7.0012E-01 | -2.3718E+00 | 2.1403E+00 | 4.4418E-01 | -7.6258E-01 | -1.7961E-02 | -3.1854E-02 |
| 6 | -22.148 | 1.0446E+00 | -2.3913E+00 | 2.8173E+00 | -4.4574E+00 | 7.1897E+00 | -5.6183E+00 | 1.5749E+00 |
| 7 | -0.65327 | -2.376E-02 | -8.2415E-02 | 2.5864E-01 | 3.1756E-01 | -1.9282E+00 | 2.335E+00 | -8.4385E-01 |
| 8 | -7.5498 | -2.5758E-01 | -9.1405E-01 | 2.2069E+00 | -2.8255E+00 | 2.2195E+00 | -9.2349E-01 | 1.5351E-01 |
| 9 | -1.7858 | -5.5751E-01 | 5.6409E-01 | -4.13E-01 | 2.0421E-01 | -6.4744E-02 | 1.1761E-02 | -9.3059E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 52.53 | mm | 0.42 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.84 | mm | 0.351 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.31 | mm | 0.0985 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
