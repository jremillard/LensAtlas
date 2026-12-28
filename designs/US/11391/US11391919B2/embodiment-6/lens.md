# Telephoto lens, 6 elements, 14.38 mm, f/3.45

- lens: US11391919B2/embodiment-6
- source: US11391919B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.38
- f_number: 3.45
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.38 mm at f/3.45, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.866 | air |  |
| 2 | 2.975 | 1.393 | 1.534 / 55.9 | element 1, asphere |
| 3 | 20.582 | 0.141 | air | asphere |
| 4 | 18.24 | 0.27 | 1.614 / 26 | element 2, asphere |
| 5 | 4.634 | 0.555 | air | asphere |
| 6 | -61.032 | 0.26 | 1.566 / 37.4 | element 3, asphere |
| 7 | 4.709 | 0.173 | air | asphere |
| 8 | infinity | -0.057 | air | stop |
| 9 | 3.529 | 0.93 | 1.583 / 59.5 | element 4, asphere |
| 10 | -87.421 | 1.483 | air | asphere |
| 11 | -3.431 | 0.3 | 1.566 / 37.4 | element 5, asphere |
| 12 | 18.204 | 0.157 | air | asphere |
| 13 | infinity | -0.122 | air |  |
| 14 | 3.463 | 0.477 | 1.669 / 19.5 | element 6, asphere |
| 15 | 7.741 | 3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 3.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34857 | 1.1061E-03 | 5.9672E-04 | 1.4392E-05 | -8.0983E-05 | 3.7696E-05 | -7.9585E-06 | 7.0292E-07 |
| 3 | 90 | 9.1711E-03 | -1.6428E-02 | 1.4722E-02 | -7.0844E-03 | 1.8335E-03 | -2.3965E-04 | 1.2308E-05 |
| 4 | -84.143 | 3.9853E-02 | -7.1472E-02 | 6.4573E-02 | -3.1726E-02 | 8.83E-03 | -1.3058E-03 | 7.9247E-05 |
| 5 | 5.3103 | 3.1362E-02 | -7.5087E-02 | 6.653E-02 | -2.9835E-02 | 6.5144E-03 | -4.48E-04 | -3.7199E-05 |
| 6 | -99 | -3.9228E-02 | 2.1354E-02 | -5.4715E-04 | -5.76E-03 | 2.6736E-03 | -4.4224E-04 | 1.9705E-05 |
| 7 | -6.0039 | -5.8052E-02 | 5.4757E-02 | -2.9781E-02 | 7.239E-03 | -1.1799E-04 | -2.6232E-04 | 3.4746E-05 |
| 9 | -16.251 | 3.6307E-02 | -1.3345E-02 | 3.6432E-03 | -3.5936E-04 | -3.1204E-05 | 0 | 0 |
| 10 | 30.195 | 1.0707E-02 | -1.07E-02 | 5.8041E-03 | -1.6001E-03 | 1.439E-04 | 0 | 0 |
| 11 | -28.253 | 1.4922E-03 | -7.0018E-02 | 5.4869E-02 | -3.3012E-02 | 1.4427E-02 | -3.9395E-03 | 5.1395E-04 |
| 12 | -93.703 | 6.8617E-02 | -7.4856E-02 | 3.1067E-02 | -7.7544E-03 | 3.1774E-03 | -1.5407E-03 | 3.0287E-04 |
| 14 | -23.221 | 5.869E-03 | 1.9993E-02 | -3.503E-02 | 2.6822E-02 | -1.0264E-02 | 1.7941E-03 | -9.0789E-05 |
| 15 | -36.202 | -3.4889E-02 | 3.0776E-02 | -2.0718E-02 | 1.0992E-02 | -3.3899E-03 | 4.2841E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.38 | mm | 0.0575 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.71 | mm | 0.0617 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.84 | mm | 0.0467 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.07 | mm | 0.0406 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.96 | mm | 0.0717 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
