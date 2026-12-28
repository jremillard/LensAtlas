# Miniature camera lens, 7 elements, 4.075 mm, f/1.78

- lens: US10795125B2/embodiment-3
- source: US10795125B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.075
- f_number: 1.78
- half_field_deg: 40.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Ptd. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.075 mm at f/1.78, with a half field
of 40.03 degrees.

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
- Half field: 40.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop in the patent, stop |
| 2 | infinity | -0.313 | air | stop in the patent |
| 3 | 2.12612386 | 0.56 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 4 | 5.905562125 | 0.049 | air | 2 in the patent, asphere |
| 5 | 3.712845683 | 0.375 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 6 | 3.031483696 | 0.503 | air | 4 in the patent, asphere |
| 7 | -4.811760773 | 0.209 | 1.9717 / 22.41 | 5 in the patent, element 3, asphere |
| 8 | -7.318293895 | 0.032 | air | 6 in the patent, asphere |
| 9 | 7.952852518 | 0.45 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 10 | 112.5014659 | 0.516 | air | 8 in the patent, asphere |
| 11 | -35.4970163 | 0.872 | 1.5441 / 56.12 | 9 in the patent, element 5, asphere |
| 12 | -1.092327428 | 0.031 | air | 10 in the patent, asphere |
| 13 | -6.009885754 | 0.306 | 1.7029 / 24.96 | 11 in the patent, element 6, asphere |
| 14 | -8.968844522 | 0.289 | air | 12 in the patent, asphere |
| 15 | -11.41802769 | 0.315 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 16 | 1.228895833 | 0.6 | air | 14 in the patent, asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 18 | infinity | 0.408 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.07241 | 1.1098E-02 | 5.8804E-03 | -1.6977E-03 | 1.3871E-03 | 1.6383E-03 | 3.7486E-04 | -9.3476E-04 |
| 4 | -100.01 | -6.821E-03 | 4.4454E-04 | 4.411E-03 | -9.8793E-04 | -3.9316E-03 | -6.7257E-04 | 1.3337E-03 |
| 5 | -23.342 | -2.6987E-02 | -6.0687E-03 | 3.3532E-03 | -3.4159E-03 | 1.2656E-03 | -8.8633E-05 | 1.071E-03 |
| 6 | -4.6312 | -8.0948E-03 | -1.4187E-02 | -2.3722E-04 | -2.2648E-04 | 8.8695E-04 | 7.1099E-05 | 3.8669E-03 |
| 7 | 16.304 | -5.4557E-03 | -4.1045E-02 | -2.2298E-02 | 3.0002E-03 | 6.6681E-03 | -3.1675E-03 | 3.6121E-03 |
| 8 | 23.12 | -7.6621E-03 | -3.5667E-02 | -5.0221E-03 | 5.5907E-03 | 3.9369E-03 | 5.1635E-04 | -2.0293E-03 |
| 9 | 6.5015 | -6.224E-02 | 1.0626E-02 | 2.9927E-03 | -5.4372E-04 | -2.1852E-04 | 6.45E-05 | -7.5999E-05 |
| 10 | -80.947 | -6.2611E-02 | 2.8017E-03 | -1.6978E-04 | -1.0253E-03 | -2.3973E-04 | 1.654E-04 | 1.3785E-04 |
| 11 | -64.548 | -2.9333E-02 | 2.0095E-03 | 1.8947E-03 | -1.2232E-03 | -1.3892E-04 | 3.1543E-05 | 9.2974E-06 |
| 12 | -3.639 | -5.5713E-02 | 1.8695E-02 | -2.9665E-04 | -2.0648E-04 | -4.6353E-05 | 2.908E-06 | -2.8979E-06 |
| 13 | 2.0982 | -1.2487E-02 | 2.0525E-04 | 1.2192E-04 | 1.087E-05 | 2.5726E-06 | 6.1662E-07 | -3.7269E-08 |
| 14 | -25.974 | -1.0825E-02 | 1.9591E-04 | 3.8673E-05 | 4.156E-06 | -7.3989E-07 | -7.7333E-09 | 7.6112E-08 |
| 15 | 6.6524 | -9.1342E-03 | 2.318E-03 | 2.1623E-05 | -1.297E-05 | -6.8925E-07 | 5.9533E-09 | 4.3797E-09 |
| 16 | -6.4996 | -2.0015E-02 | 3.6956E-03 | -4.6941E-04 | 2.0541E-05 | 8.51E-07 | -7.8372E-09 | -6.6831E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.075 | mm | 0.0163 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.778 | mm | 0.0462 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.105 | mm | 0.257 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.925 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.757 | mm | 0.126 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.044 | mm | 0.0164 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -26.824 | mm | 0.215 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.046 | mm | 0.0164 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.03 deg | 3.475 | mm | 0.0695 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
- The printed diagonal field of 67.73° is taken as a misprint: it contradicts the focal length and
  image height; about 80° is used.
- **Doubtful values** `f_element2` (calculated -32.4078), `f_element3` (calculated -15.0776),
  `f_element6` (calculated -27.0717): printed value is about 1% smaller in size than the table's
  radii and index give.
