# Miniature camera lens, 5 elements, 7.489 mm, f/1.87

- lens: US9042035B2/embodiment-5
- source: US9042035B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.489
- f_number: 1.87
- half_field_deg: 33.31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.489 mm at
f/1.87, with a half field of 33.31 degrees.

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
- Half field: 33.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.07 | 1.55 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -24.314 | 0 | air | asphere |
| 3 | infinity | 0.444 | air | stop |
| 4 | -6.563 | 0.6 | 1.65055 / 21.53 | element 2, asphere |
| 5 | -600 | 0.62 | air | asphere |
| 6 | 3.654 | 0.79 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 4.698 | 0.693 | air | asphere |
| 8 | -25.676 | 1.47 | 1.53113 / 55.75 | element 4, asphere |
| 9 | -2.294 | 0.652 | air | asphere |
| 10 | -107.285 | 0.6 | 1.53113 / 55.75 | element 5, asphere |
| 11 | 2.057 | 0.581 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.366E-03 | -6.384E-04 | 1.608E-04 | -5.272E-05 | 0 |
| 2 | 0 | -3.655E-03 | -5.715E-04 | -4.131E-04 | 5.144E-05 | 0 |
| 4 | 0 | 4.826E-03 | -8.496E-04 | -5.772E-04 | 1.218E-04 | 0 |
| 5 | 0 | -1.689E-03 | 1.579E-03 | -5.909E-04 | 7.184E-05 | 0 |
| 6 | 0 | -1.816E-02 | 6.623E-04 | -7.566E-05 | -7.125E-06 | 0 |
| 7 | 0 | -4.732E-03 | -2.556E-03 | 3.243E-04 | -3.192E-05 | 0 |
| 8 | 0 | 9.497E-03 | -1.639E-03 | -1.331E-04 | -1.866E-06 | 0 |
| 9 | -5.975 | -8.912E-03 | 3.28E-03 | -7.437E-04 | 4.725E-05 | 0 |
| 10 | 0.0001549 | -2.677E-02 | 2.463E-03 | -3.603E-04 | 1.855E-05 | 0 |
| 11 | -6.569 | -1.522E-02 | 1.412E-03 | -1.186E-04 | 4.749E-06 | -7.443E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.489 | mm | 0.03 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.979 | mm | 0.00792 | printed | TABLE-US-00014 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.31 deg | 4.84 | mm | 0.0968 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.99768): printed BF is the table's image distance
  (0.581+0.3/1.5168+1.2=1.979), not the paraxial focus the patent defines.
