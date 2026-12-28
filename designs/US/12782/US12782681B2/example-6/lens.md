# Wide-angle lens, 6 elements, 2.945 mm, f/2.57

- lens: US12782681B2/example-6
- source: US12782681B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.945
- f_number: 2.57
- half_field_deg: 52.76
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 2.945 mm at
f/2.57, with a half field of 52.76 degrees.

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
- Half field: 52.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.624 | 0.4 | 1.53504 / 55.7 | element 1, asphere |
| 2 | -6.036 | 0.72 | air | asphere |
| 3 | infinity | 0.13 | air | stop |
| 4 | -8.191 | 0.66 | 1.53504 / 55.7 | element 2, asphere |
| 5 | -2.039 | 0.32 | air | asphere |
| 6 | 7.725 | 1.21 | 1.53504 / 55.7 | element 3, asphere |
| 7 | -2.594 | 0.28 | air | asphere |
| 8 | -0.843 | 0.35 | 1.6707 / 19.3 | element 4, asphere |
| 9 | -1.269 | 0.1 | air | asphere |
| 10 | 3.121 | 0.85 | 1.5439 / 56 | element 5, asphere |
| 11 | 64.912 | 0.23 | air | asphere |
| 12 | 2.437 | 0.55 | 1.6707 / 19.3 | element 6, asphere |
| 13 | 1.439 | 0.6 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10 | 6.03554E-02 | -1.59995E-02 | 2.99761E-03 | -2.94646E-04 | 1.17489E-05 |
| 2 | -9.96687 | 1.33583E-01 | -3.64447E-02 | 2.32001E-02 | -1.21158E-02 | 3.96097E-03 |
| 4 | 0 | -7.63143E-02 | -3.08724E-02 | -2.90072E-02 | -2.44607E-02 | 0 |
| 5 | 0 | -7.2844E-02 | -1.77884E-02 | 1.38527E-02 | -2.51818E-02 | 0 |
| 6 | 0 | -3.11454E-02 | 1.41508E-02 | -6.95509E-03 | -3.06658E-05 | 0 |
| 7 | 0 | -4.49178E-02 | 1.48582E-02 | -5.71955E-03 | 2.46606E-04 | 0 |
| 8 | -1.87509 | 5.63301E-03 | 2.49331E-02 | -8.76314E-03 | 1.18459E-03 | 0 |
| 9 | -1.54008 | 7.3624E-02 | -2.05254E-02 | 8.26123E-03 | -1.1472E-03 | 0 |
| 10 | -8.66931 | 1.10526E-02 | -6.33933E-03 | -1.89969E-04 | 8.46076E-05 | 0 |
| 11 | 626.56 | 5.48271E-02 | -2.1099E-02 | 2.7263E-03 | -1.5554E-04 | 0 |
| 12 | -0.37667 | -8.12549E-02 | 3.99403E-03 | 9.77794E-04 | -1.72885E-04 | 6.42501E-06 |
| 13 | -3.16175 | -4.63295E-02 | 7.65771E-03 | -6.88444E-04 | 3.3971E-05 | -7.98143E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.945 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.046 | mm | 0.0724 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.891 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.784 | mm | 0.0303 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.584 | mm | 0.0447 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.33 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.76 deg | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.73635): the printed height is that without distortion.
