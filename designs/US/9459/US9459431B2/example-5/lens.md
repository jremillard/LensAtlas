# Wide-angle lens, 3 elements, 2.619 mm, f/4

- lens: US9459431B2/example-5
- source: US9459431B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.619
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 3 elements and 6 aspheric surfaces. The focal length is 2.619 mm at
f/4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -8, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8638 | 0.8122 | 1.563907 / 42.9 | element 1, asphere |
| 2 | 9.7458 | 0.7683 | air | asphere |
| 3 | -79.0898 | 0.941 | 1.632 / 23.4 | element 2, asphere |
| 4 | infinity | 0.9983 | 1.53048 / 55.7 | stop |
| 5 | -1.1172 | 0.2 | air | asphere |
| 6 | -36.5727 | 0.8 | 1.632 / 23.4 | element 3, asphere |
| 7 | 6.6137 | 1.4998 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.169764 | -3.55E-03 | -1.55E-03 | 2.73E-04 | -1.17E-05 | 4.44E-10 |
| 2 | 11.05146 | 6.1645E-02 | -2.671E-02 | 1.7441E-02 | -6.44E-03 | 1E-03 |
| 3 | -30 | 2.97086E-01 | -6.1804E-01 | 5.91081E-01 | -2.5029E-01 | -2.11E-03 |
| 5 | -17.7084 | -4.8344E-01 | 2.07365E-01 | 6.00891E-01 | -1.37669E+00 | 7.29E-01 |
| 6 | -17.4896 | 2.53486E-01 | -3.667E-01 | 1.76832E-01 | 1.9771E-02 | -3.58E-02 |
| 7 | 12.82631 | 5.1465E-02 | -5.884E-02 | 2.0452E-02 | -3.44E-03 | 4.61E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.619 | mm | 0.0105 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.4998 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 85.0 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, which
  surfaces belong to an element, curved image surface.
