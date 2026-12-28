# Wide-angle lens, 5 elements, 3.16 mm, f/1.8

- lens: US9588319B2/embodiment-4
- source: US9588319B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.16 mm at f/1.8,
with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.08253 | 0.342758 | 1.565 / 58 | element 1, asphere |
| 2 | -47.62 | -0.07089 | air | asphere |
| 3 | infinity | 0.730701 | air | stop |
| 4 | -0.92931 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.02301 | 0.050001 | air | asphere |
| 6 | 5.94785 | 1.791304 | 1.565 / 58 | element 3, asphere |
| 7 | -1.98819 | 0.639937 | air | asphere |
| 8 | -1.66652 | 0.213679 | 1.607 / 26.6 | element 4, asphere |
| 9 | -8.19577 | 0.050306 | air | asphere |
| 10 | 1.70235 | 0.365536 | 1.65 / 21.4 | element 5, asphere |
| 11 | 1.59948 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.210677 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.470242 | -3.33855E-02 | 4.52792E-04 | -3.48604E-02 | 4.66502E-03 | -1.08137E-03 | -5.7106E-03 |
| 2 | 49.108866 | -3.16406E-02 | -4.60281E-02 | 6.7425E-03 | -5.44651E-03 | -9.11669E-03 | 1.07261E-03 |
| 4 | -1.441745 | -7.03643E-02 | 2.28548E-02 | 1.85668E-02 | 5.11927E-02 | 2.95662E-03 | -3.07039E-02 |
| 5 | -1.78912 | -8.58191E-02 | 1.89588E-02 | 5.95698E-02 | 9.45137E-03 | -9.1998E-03 | -4.59178E-03 |
| 6 | -45.99312 | -1.87133E-02 | 8.87459E-03 | -4.22299E-03 | -1.13151E-03 | 1.16751E-03 | -1.83389E-04 |
| 7 | -0.729078 | -3.88001E-02 | 6.80803E-03 | 1.61606E-03 | -5.84649E-04 | -2.361E-04 | 6.24258E-05 |
| 8 | -0.294289 | 2.5185E-03 | 1.48499E-02 | -7.14305E-04 | -4.25187E-04 | -5.10102E-05 | 4.11624E-05 |
| 9 | -43.179444 | 1.27953E-02 | -1.14409E-03 | -1.35844E-05 | 6.45794E-06 | 3.34295E-07 | -6.7519E-08 |
| 10 | -26.08179 | -1.01772E-02 | 5.00146E-04 | -6.4837E-05 | 2.10761E-05 | -1.81809E-06 | 4.49934E-08 |
| 11 | -20.971524 | -3.99499E-03 | -3.31262E-04 | 7.98168E-06 | 2.76453E-06 | -6.29397E-08 | -1.68225E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1603 | mm | 0.0126 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.65021 | mm | 0.0532 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -99.9614 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.86281 | mm | 0.0229 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.46612 | mm | 0.0277 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 99.2401 | mm | 0.794 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element2` (calculated -98.0816), `f_element5` (calculated 101.851): nearly
  powerless meniscus (two large terms cancel), so the focal length is very sensitive to
  rounding/index; calc differs about 2-3%.
