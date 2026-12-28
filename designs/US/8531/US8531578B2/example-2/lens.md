# Wide-angle lens, 4 elements, 0.753 mm, f/2.8

- lens: US8531578B2/example-2
- source: US8531578B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.753
- f_number: 2.8
- half_field_deg: 102.15
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 5 aspheric surfaces. The
focal length is 0.753 mm at f/2.8, with a half field of 102.15 degrees.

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
- Half field: 102.149 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.266 | 1.198 | 1.83481 / 42.72 | element 1 |
| 2 | 3.882 | 2.547 | air |  |
| 3 | 2.69 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.694 | 0.859 | air | asphere |
| 5 | 1.967 | 1.745 | 1.6355 / 23.89 | element 3, asphere |
| 6 | -6.055 | 0.671 | air | asphere |
| 7 | infinity | 0.547 | air | stop |
| 8 | 3.184 | 1.433 | 1.58913 / 61.24 | element 4 |
| 9 | -1.177 | 0.9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -30 | -1.3478E-02 | 1.3586E-03 | -5.5396E-05 | 4.5377E-07 | 0 |
| 4 | -1 | -1.4175E-02 | -8.883E-02 | 3.8392E-02 | -5.0309E-03 | 0 |
| 5 | 0 | 5.6194E-02 | -6.4821E-02 | 2.4513E-02 | -3.5021E-03 | 0 |
| 6 | 0 | 3.2029E-02 | -6.3523E-03 | 1.7772E-03 | -1.4859E-03 | 5.7499E-04 |
| 9 | -2 | -2.3177E-02 | 9.0449E-02 | -4.593E-02 | 8.6151E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.753 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.35 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.701 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
