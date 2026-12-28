# Wide-angle lens, 6 elements, 0.96 mm, f/2.76

- lens: US8576501B2/example-20
- source: US8576501B2
- example: Numerical Example 20, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2.76
- half_field_deg: 101.62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, image
pickup lens device, monitor camera, and digital apparatus". It has 6 elements and 10 aspheric
surfaces. The focal length is 0.96 mm at f/2.76, with a half field of 101.62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.656 | 0.9 | 1.83481 / 42.72 | element 1 |
| 2 | 2.952 | 2.056 | air |  |
| 3 | -10.397 | 0.8 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.182 | 0.435 | air | asphere |
| 5 | 1.808 | 1.498 | 1.632 / 23.41 | element 3, asphere |
| 6 | -4.493 | 0.222 | air | asphere |
| 7 | -3.735 | 0.8 | 1.53048 / 55.72 | element 4, asphere |
| 8 | -3.285 | 0 | air | asphere |
| 9 | infinity | 0.195 | air | stop |
| 10 | 135.095 | 1.195 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -0.806 | 0.1 | air | asphere |
| 12 | -1.05 | 0.8 | 1.632 / 23.41 | element 6, asphere |
| 13 | -1.688 | 1.4 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 5.4 | 2.1197E-02 | -8.1048E-03 | 1.1911E-03 | -6.1743E-05 |
| 4 | -1.0075 | 1.027E-01 | -6.6789E-02 | 7.4458E-03 | 1.4415E-03 |
| 5 | 0 | 1.7489E-02 | -1.033E-02 | 4.0519E-03 | 0 |
| 6 | 0 | 6.7744E-02 | 1.991E-02 | 1.3107E-02 | 0 |
| 7 | 0 | 1.1942E-01 | -2.2076E-03 | 2.0294E-02 | 1.8559E-02 |
| 8 | 0 | 2.651E-01 | -1.3237E-01 | 1.4367E+00 | -2.4886E+00 |
| 10 | 0 | 1.7803E-01 | -1.2722E-01 | 2.6231E-01 | -3.1844E-01 |
| 11 | -2 | -2.517E-01 | 2.5052E-01 | -1.2915E-02 | -1.4578E-01 |
| 12 | 0 | -1.6735E-01 | 6.1925E-01 | -2.985E-01 | 4.224E-02 |
| 13 | 0 | -8.5301E-02 | 1.0428E-01 | -2.3519E-03 | -5.1011E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.835 | mm | 0.00734 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Image height 2.11 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
