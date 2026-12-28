# Miniature camera lens, 5 elements, 3.66 mm, f/2.4

- lens: US9557528B2/example-3
- source: US9557528B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -17.923, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 1.72 | 0.57 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -9.054 | 0.08 | air | asphere |
| 4 | -33.924 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 3.178 | 0.29 | air | asphere |
| 6 | 5.525 | 0.48 | 1.5447 / 56.2 | element 3, asphere |
| 7 | infinity | 0.56 | air | asphere |
| 8 | -6.135 | 0.5 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.134 | 0.22 | air | asphere |
| 10 | -1.606 | 0.51 | 1.5318 / 56 | element 5, asphere |
| 11 | 2.665 | 0.85 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.75132 | -1.6106E-02 | -7.4358E-03 | -1.4477E-01 | 1.8711E-01 | -1.7476E-01 | 0 | 0 |
| 3 | 30 | -7.4079E-02 | 7.574E-02 | -2.5801E-01 | 1.3961E-01 | 0 | 0 | 0 |
| 4 | -30 | -2.492E-02 | 2.4525E-01 | -4.1253E-01 | 2.6638E-01 | 0 | 0 | 0 |
| 5 | -29.129 | 1.0348E-01 | 6.9009E-02 | 2.7019E-03 | -1.0666E-01 | 9.5099E-02 | 0 | 0 |
| 6 | -30 | -1.1318E-01 | 6.1724E-02 | -4.1786E-02 | 4.0932E-02 | 6.8663E-02 | -4.468E-02 | 0 |
| 7 | 0 | -1.1322E-01 | 1.2944E-02 | -1.9284E-02 | 1.1119E-02 | 1.0976E-02 | 1.2316E-02 | -2.3129E-03 |
| 8 | -30 | -8.107E-02 | 1.2107E-02 | 5.7044E-03 | -2.7163E-02 | 3.1239E-03 | 7.8774E-03 | -2.1597E-03 |
| 9 | -4.2975 | -6.9868E-02 | 7.6015E-02 | -1.5567E-02 | -1.6435E-03 | 3.4413E-04 | 1.6006E-04 | -3.6705E-05 |
| 10 | -7.3593 | -8.0461E-02 | 3.0333E-02 | 1.1607E-03 | -1.0572E-03 | -9.4938E-05 | 3.4068E-05 | -5.6844E-07 |
| 11 | -28.203 | -4.6691E-02 | 9.9459E-03 | -3.0392E-03 | 5.2059E-04 | -3.2382E-05 | -7.8153E-06 | 1.249E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.85 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms, curved image surface.
- The image surface is curved (radius -17.923). The image height is half of the printed 2Y = 5.71
  mm, which the patent measures as an arc along that surface.
