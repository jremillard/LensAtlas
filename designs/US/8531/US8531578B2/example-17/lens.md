# Wide-angle lens, 4 elements, 0.754 mm, f/2.8

- lens: US8531578B2/example-17
- source: US8531578B2
- example: Example 17, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.754
- f_number: 2.8
- half_field_deg: 102.34
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.754 mm at f/2.8, with a half field of 102.34 degrees.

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
- Half field: 102.336 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.082 | 1.2 | 1.83481 / 42.72 | element 1 |
| 2 | 3.673 | 2.511 | air |  |
| 3 | 2.971 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.731 | 0.877 | air | asphere |
| 5 | 1.892 | 1.845 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -3.516 | 0.62 | air | asphere |
| 7 | infinity | 0.504 | air | stop |
| 8 | 6.123 | 1.444 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -0.964 | 0.9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -30 | -1.7303E-02 | 2.4328E-03 | -2.5632E-04 | 1.2614E-05 |
| 4 | -1 | 5.1358E-03 | -7.2334E-02 | 2.5766E-02 | -2.9839E-03 |
| 5 | 0 | 6.3485E-02 | -6.7401E-02 | 2.5268E-02 | -3.8803E-03 |
| 6 | 0 | 3.8928E-02 | -9.393E-03 | 5.3611E-03 | -3.7946E-03 |
| 8 | 0 | -1.235E-01 | 1.7733E-01 | -1.9928E-01 | 9.4716E-02 |
| 9 | -2 | -1.232E-01 | 1.2257E-01 | -7.1889E-02 | 1.8416E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.754 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.35 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Image height 1.7 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
