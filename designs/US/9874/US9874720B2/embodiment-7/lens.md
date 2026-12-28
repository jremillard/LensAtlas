# Miniature camera lens, 5 elements, 4.28 mm, f/2.35

- lens: US9874720B2/embodiment-7
- source: US9874720B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.35
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.28 mm at f/2.35, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.566 | 0.595 | 1.544 / 55.9 | element 1, asphere |
| 2 | -90.733 | 0.002 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -114.78 | 0.245 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.692 | 0.347 | air | asphere |
| 6 | 97.739 | 0.425 | 1.639 / 23.5 | element 3, asphere |
| 7 | -28.71 | 0.593 | air | asphere |
| 8 | 5.042 | 0.458 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.913 | 0.314 | air | asphere |
| 10 | 1.929 | 0.809 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.675 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.3259 | 1.0545E-01 | -5.2389E-02 | 9.154E-02 | -1.8423E-01 | 1.6136E-01 | -5.1759E-02 | -1.0472E-02 |
| 2 | -90 | -1.7243E-01 | 4.1323E-01 | -4.1649E-01 | 3.014E-01 | -4.746E-01 | 5.7776E-01 | -2.6979E-01 |
| 4 | -90 | -2.1888E-01 | 6.2855E-01 | -4.035E-01 | -7.7626E-01 | 2.0824E+00 | -1.9367E+00 | 6.6968E-01 |
| 5 | -32.984 | -4.1211E-02 | 3.932E-01 | -1.1232E+00 | 2.8071E+00 | -4.6165E+00 | 4.1896E+00 | -1.5715E+00 |
| 6 | 89.864 | -1.6732E-01 | 1.5354E-01 | -5.5628E-01 | 1.4735E+00 | -2.3056E+00 | 2.0069E+00 | -7.2635E-01 |
| 7 | -26.176 | -1.224E-01 | 3.4599E-02 | 2.7087E-02 | -9.2145E-02 | 1.4832E-01 | -9.0621E-02 | 2.6153E-02 |
| 8 | -90 | -3.5331E-02 | 9.1346E-03 | -1.0518E-01 | 1.1676E-01 | -6.5693E-02 | 1.6391E-02 | -1.1273E-03 |
| 9 | -73.862 | 7.8637E-04 | -3.2783E-02 | 8.1468E-03 | 2.6828E-03 | -2.3517E-03 | 6.2468E-04 | -5.9896E-05 |
| 10 | -22.539 | -8.285E-02 | 3.3239E-03 | 7.1674E-03 | -1.7762E-03 | 1.3682E-04 | 2.8413E-06 | -6.4E-07 |
| 11 | -9.4754 | -4.4571E-02 | 9.3277E-03 | -3.2288E-03 | 8.0066E-04 | -1.2446E-04 | 1.0987E-05 | -4.0222E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.77 | mm | 0.278 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.78 | mm | 0.0942 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 191.52 | mm | 1.53 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
