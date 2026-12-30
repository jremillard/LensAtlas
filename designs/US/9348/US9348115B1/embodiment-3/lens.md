# Wide-angle lens, 5 elements, 1.28 mm, f/2.07

- lens: US9348115B1/embodiment-3
- source: US9348115B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.07
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 8 aspheric surfaces. The focal
length is 1.28 mm at f/2.07, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.331 | 0.75 | 1.723 / 38 | element 1 |
| 2 | 1.793 | 1.529 | air |  |
| 3 | 54.364 | 2.678 | 1.639 / 23.5 | element 2, asphere |
| 4 | -58.713 | 0.02 | air | asphere |
| 5 | infinity | 0.234 | air | stop |
| 6 | 2.091 | 1.02 | 1.535 / 55.7 | element 3, asphere |
| 7 | -1.086 | 0.333 | air | asphere |
| 8 | -0.727 | 0.45 | 1.639 / 23.5 | element 4, asphere |
| 9 | 58.221 | 0.137 | air | asphere |
| 10 | 2.19 | 1.308 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.259 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -99 | 1.0707E-02 | -2.6203E-02 | 1.534E-02 | -6.9839E-03 | 1.7455E-03 | -1.7135E-04 |
| 4 | 10.114 | -1.6994E-01 | 1.6934E-01 | -1.7967E-01 | 1.4466E-01 | 1.3152E-04 | 0 |
| 6 | -2.8691 | -2.3801E-01 | 1.6571E-01 | -4.4708E-01 | 2.7823E-01 | 1.9438E-18 | 8.2236E-05 |
| 7 | -0.63741 | 1.4606E-02 | 4.3584E-02 | -1.2842E-01 | 6.4993E-02 | 1.9428E-18 | 0 |
| 8 | -0.87595 | 2.4428E-01 | 8.0896E-03 | 3.3224E-02 | -1.9526E-02 | 1.8809E-18 | 0 |
| 9 | 99 | -3.3954E-02 | 1.2094E-02 | -3.6237E-04 | -1.7578E-03 | 3.505E-18 | 0 |
| 10 | -5.7412 | -7.5569E-02 | 1.2814E-01 | -1.29E-01 | 7.4575E-02 | -2.4451E-02 | 3.1759E-03 |
| 11 | -4.6789 | -1.264E-01 | 1.6777E-01 | -9.6639E-02 | 3.4143E-02 | -8.0794E-03 | 8.9063E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 44.59 | mm | 0.357 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.12 | mm | 0.00896 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 3, 4, 8, 10, 11
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
