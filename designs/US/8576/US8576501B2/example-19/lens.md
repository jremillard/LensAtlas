# Wide-angle lens, 6 elements, 1.01 mm, f/2.83

- lens: US8576501B2/example-19
- source: US8576501B2
- example: Numerical Example 19, TABLE-US-00020 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.01
- f_number: 2.83
- half_field_deg: 104.18
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, image
pickup lens device, monitor camera, and digital apparatus". It has 6 elements and 10 aspheric
surfaces. The focal length is 1.01 mm at f/2.83, with a half field of 104.18 degrees.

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
- Half field: 104.183 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.286 | 0.9 | 1.83481 / 42.72 | element 1 |
| 2 | 2.3 | 1.638 | air |  |
| 3 | 38.903 | 0.8 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.812 | 0.416 | air | asphere |
| 5 | 1.623 | 1.392 | 1.632 / 23.41 | element 3, asphere |
| 6 | -4.562 | 0.561 | air | asphere |
| 7 | infinity | 0.132 | air | stop |
| 8 | 6.361 | 0.921 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.232 | 0.171 | air | asphere |
| 10 | -1.225 | 0.8 | 1.632 / 23.41 | element 5, asphere |
| 11 | -3.876 | 0.1 | air | asphere |
| 12 | 3.352 | 0.8 | 1.53048 / 55.72 | element 6, asphere |
| 13 | -3.49 | 1.4 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 292.36 | -3.1371E-02 | 2.2308E-03 | 5.2741E-04 | -1.5873E-05 | -1.1768E-05 |
| 4 | -1 | 1.758E-02 | -1.7156E-02 | -3.7365E-03 | -5.6654E-03 | 2.7674E-03 |
| 5 | 0 | 3.8489E-02 | 7.7933E-03 | -7.6891E-03 | -2.8251E-03 | 0 |
| 6 | 0 | 4.9059E-02 | 2.021E-02 | -8.2269E-04 | -1.0916E-02 | 0 |
| 8 | 0 | 2.0052E-02 | -1.8626E-01 | -4.0585E-01 | 4.0853E-01 | 0 |
| 9 | 0 | 8.8455E-02 | -2.7312E-01 | -2.4511E-01 | 2.9471E-01 | 0 |
| 10 | 0 | 6.2956E-02 | -1.5499E-01 | -2.872E-01 | 4.2477E-01 | 0 |
| 11 | 0 | -1.0227E-01 | 3.3583E-02 | 2.6008E-02 | -1.4902E-02 | 0 |
| 12 | 0 | 1.1593E-02 | 4.0494E-03 | -1.0841E-03 | 5.4889E-04 | -1.1743E-03 |
| 13 | -0.54212 | 1.7965E-01 | -3.1584E-02 | 8.052E-04 | -9.2598E-05 | -1.0121E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.01 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.872 | mm | 0.00749 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Image height 2.11 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
