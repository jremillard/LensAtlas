# Camera lens, 7 elements, 24.15 mm, f/1.78

- lens: US9841586B2/example-5
- source: US9841586B2
- example: Numerical Example 5, TABLE-US-00029 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.15
- f_number: 1.78
- half_field_deg: 24.12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus, and camera system". It has 7 elements and 4
aspheric surfaces. The focal length is 24.15 mm at f/1.78, with a half field of 24.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1239 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7164 | 3.7075 | 1.94595 / 18 | element 1 |
| 2 | 178.4678 | 1.8488 | air |  |
| 3 | -255.1506 | 0.7 | 1.84666 / 23.8 | element 2 |
| 4 | 11.7397 | 15.1709 | air |  |
| 5 | -273.4632 | 5.36 | 1.5338 / 55.6 | element 3, asphere |
| 6 | -19.3263 | 1.0357 | air | asphere |
| 7 | infinity | 1.4643 | air | stop |
| 8 | 28.3956 | 4.1482 | 1.72916 / 54.7 | element 4 |
| 9 | -89.348 | 1.3821 | air |  |
| 10 | 42.8199 | 2.3589 | 1.6355 / 23.9 | element 5, asphere |
| 11 | 10.5936 | 7.4461 | air | asphere |
| 12 | 22.1421 | 5.911 | 1.5338 / 55.6 | element 6 |
| 13 | -24.3895 | 7.6193 | air |  |
| 14 | -14.8482 | 0.8 | 1.5168 / 64.2 | element 7 |
| 15 | -30.3507 | 10.4301 | air |  |
| 16 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.99272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | -14.0898 | -4.06632E-05 | 5.24314E-07 | -1.82351E-08 | 2.58975E-10 | -6.08695E-13 | -1.20636E-14 | 7.23165E-17 |
| 6 | -1.07472 | -3.07368E-05 | -7.85089E-08 | 2.97635E-10 | -1.04537E-10 | 2.75209E-12 | -2.53195E-14 | 8.30044E-17 |
| 10 | 12.1551 | -2.15878E-04 | 2.35425E-06 | -2.98953E-08 | 7.56047E-11 | 5.37545E-12 | -7.93906E-14 | 3.37126E-16 |
| 11 | -0.598312 | -2.46478E-04 | 3.41E-06 | -3.62066E-08 | -8.31722E-10 | 3.90458E-11 | -5.34728E-13 | 2.51787E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.1502 | mm | 0.0966 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.9927 | mm | 0.0121 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.1239 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 10.0502): the printed height is that without distortion.
