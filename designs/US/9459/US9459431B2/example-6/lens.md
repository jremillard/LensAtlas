# Wide-angle lens, 3 elements, 2.044 mm, f/4

- lens: US9459431B2/example-6
- source: US9459431B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.044
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 3 elements and 6 aspheric surfaces. The focal length is 2.044 mm at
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
- The image surface is a sphere with a radius of -31.309, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.809 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.971 | 0.639 | air | asphere |
| 3 | 4.274 | 0.8 | 1.632 / 23.4 | element 2, asphere |
| 4 | infinity | 1.561 | 1.53048 / 55.7 | stop |
| 5 | -1.013 | 0.2 | air | asphere |
| 6 | 2.722 | 0.8 | 1.632 / 23.4 | element 3, asphere |
| 7 | 1.276 | 1.5 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -21.881 | -8.0722E-04 | -9.6168E-04 | 2.8488E-04 | -1.7882E-05 | -2.8835E-07 |
| 2 | -0.733 | -4.2166E-04 | -1.1618E-01 | 9.015E-02 | -2.956E-02 | 3.5666E-03 |
| 3 | 11.417 | -1.8083E-01 | 2.7486E-03 | 6.475E-02 | -1.7373E-02 | -7.9106E-02 |
| 5 | -3.134 | -3.1408E-01 | 3.896E-01 | -4.7998E-01 | 3.8449E-01 | -1.2006E-01 |
| 6 | -29.7866 | 4.4035E-02 | -1.1134E-01 | 8.5438E-02 | -2.9855E-02 | 3.7576E-03 |
| 7 | -4.1415 | -2.7543E-02 | -3.7997E-03 | 5.6178E-03 | -1.6327E-03 | 1.3315E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.044 | mm | 0.00818 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 85.0 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, which
  surfaces belong to an element, curved image surface.
