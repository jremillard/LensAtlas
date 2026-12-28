# Miniature camera lens, 4 elements, 3.43 mm, f/2.06

- lens: US9995908B2/embodiment-3
- source: US9995908B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.06
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.43 mm at f/2.06, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 1.515 | 0.776 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.068 | 0.354 | air | asphere |
| 4 | -2.15 | 0.352 | 1.66 / 20.4 | element 2, asphere |
| 5 | -18.964 | 0.046 | air | asphere |
| 6 | infinity | 0.152 | air |  |
| 7 | 1.81 | 0.435 | 1.544 / 55.9 | element 3, asphere |
| 8 | 228.178 | 0.659 | air | asphere |
| 9 | 1.668 | 0.345 | 1.544 / 55.9 | element 4, asphere |
| 10 | 0.99 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2479 | -2.0726E-02 | 4.0401E-01 | -1.5888E+00 | 3.1008E+00 | -3.0551E+00 | 1.1559E+00 | 0 |
| 3 | 56.812 | -1.5198E-01 | 2.6411E-01 | -1.2669E+00 | 2.2081E+00 | -1.8188E+00 | 5.6725E-01 | 0 |
| 4 | -37.073 | -7.8523E-01 | 1.5861E+00 | -3.2543E+00 | 5.3469E+00 | -4.4747E+00 | 1.4006E+00 | 0 |
| 5 | -89.999 | -4.7198E-01 | 3.5212E-01 | 6.1421E-01 | -1.5187E+00 | 1.6395E+00 | -6.4596E-01 | 0 |
| 7 | -7.4436 | -9.958E-02 | -2.6028E-01 | 5.9691E-01 | -5.8819E-01 | 3.1426E-01 | -8.9883E-02 | 1.0905E-02 |
| 8 | 90 | 9.0004E-02 | -3.7174E-01 | 4.5925E-01 | -2.9291E-01 | 1.0515E-01 | -2.0389E-02 | 1.6463E-03 |
| 9 | -4.9437 | -3.5157E-01 | 2.3387E-02 | 1.0734E-01 | -5.6397E-02 | 1.292E-02 | -1.4522E-03 | 6.5232E-05 |
| 10 | -3.5572 | -2.4204E-01 | 9.68E-02 | -2.3376E-02 | 2.6831E-03 | 1.368E-04 | -6.2565E-05 | 3.9855E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
