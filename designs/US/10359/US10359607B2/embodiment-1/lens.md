# Wide-angle lens, 5 elements, 2.76 mm, f/2.2

- lens: US10359607B2/embodiment-1
- source: US10359607B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.2
- half_field_deg: 54.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.76 mm at f/2.2, with a half field of 54.9 degrees.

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
- Half field: 54.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.516 | 0.25 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.447 | 0.386 | air | asphere |
| 3 | infinity | 0.064 | air | stop |
| 4 | 4.761 | 0.657 | 1.534 / 55.9 | element 2, asphere |
| 5 | -2.062 | -0.057 | air | asphere |
| 6 | infinity | 0.204 | air |  |
| 7 | 4.836 | 0.26 | 1.669 / 19.5 | element 3, asphere |
| 8 | 2.435 | 0.203 | air | asphere |
| 9 | -13.329 | 0.95 | 1.544 / 56 | element 4, asphere |
| 10 | -1.197 | 0.876 | air | asphere |
| 11 | -100 | 0.549 | 1.584 / 28.2 | element 5, asphere |
| 12 | 1.506 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.325 | 4.0763E-01 | -9.9891E-02 | -4.9595E-01 | 1.4911E+00 | -1.7249E+00 | 7.7994E-01 | -1.5045E-01 |
| 2 | -1.1128 | 4.1326E-01 | 2.4617E+00 | -1.9664E+01 | 9.2746E+01 | -2.4153E+02 | 3.4158E+02 | -2.0368E+02 |
| 4 | 8.7399 | -1.3183E-02 | 2.7592E-01 | -1.6994E+00 | 5.8527E+00 | -1.3787E+01 | 1.7698E+01 | -8.6182E+00 |
| 5 | 3.9343 | -5.1371E-01 | 1.3778E+00 | -2.1422E+00 | 1.0506E-01 | 5.5258E+00 | -9.2399E+00 | 5.3142E+00 |
| 7 | -90 | -1.006E+00 | 2.1492E+00 | -3.9098E+00 | 7.775E+00 | -1.3048E+01 | 1.1933E+01 | -4.1427E+00 |
| 8 | -15.985 | -6.2484E-01 | 1.0024E+00 | -9.4918E-01 | 1.1039E+00 | -1.4286E+00 | 9.7775E-01 | -2.374E-01 |
| 9 | -3.1731 | -3.7573E-02 | -2.3747E-01 | 5.8227E-01 | -3.2817E-01 | -1.0822E-01 | 1.6178E-01 | -4.2822E-02 |
| 10 | -1.6934 | 1.4675E-02 | -2.5161E-01 | 5.8842E-01 | -7.6378E-01 | 5.4977E-01 | -1.9247E-01 | 2.5477E-02 |
| 11 | 90 | -1.8733E-01 | -1.2473E-01 | 2.9507E-01 | -2.6515E-01 | 1.1712E-01 | -2.4478E-02 | 1.9412E-03 |
| 12 | -0.88488 | -2.7759E-01 | 1.4163E-01 | -5.2011E-02 | 1.1781E-02 | -1.586E-03 | 1.1656E-04 | -3.5807E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.67 | mm | 0.0614 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
