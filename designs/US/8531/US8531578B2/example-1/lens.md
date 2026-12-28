# Wide-angle lens, 4 elements, 0.753 mm, f/2.8

- lens: US8531578B2/example-1
- source: US8531578B2
- example: Example 1, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.753
- f_number: 2.8
- half_field_deg: 101.59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.753 mm at f/2.8, with a half field of 101.59 degrees.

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
- Half field: 101.595 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.154 | 1.2 | 1.83481 / 42.72 | element 1 |
| 2 | 3.84 | 2.53 | air |  |
| 3 | 2.887 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.693 | 0.895 | air | asphere |
| 5 | 1.942 | 1.729 | 1.6355 / 23.89 | element 3, asphere |
| 6 | -5.435 | 0.671 | air | asphere |
| 7 | infinity | 0.504 | air | stop |
| 8 | 3.154 | 1.471 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.066 | 0.9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -30 | -1.3364E-02 | 1.3918E-03 | -6.9228E-05 | 1.3057E-06 | 0 |
| 4 | -1 | -1.2584E-02 | -8.8066E-02 | 3.7501E-02 | -4.8796E-03 | 0 |
| 5 | 0 | 4.6932E-02 | -6.3958E-02 | 2.4821E-02 | -3.631E-03 | 0 |
| 6 | 0 | 2.337E-02 | 1.8813E-03 | -2.2382E-03 | -5.8927E-04 | 5.1484E-04 |
| 8 | 0 | -8.2144E-02 | 1.326E-01 | -1.4095E-01 | 5.9375E-02 | 0 |
| 9 | -2 | -7.4633E-02 | 1.1084E-01 | -5.9296E-02 | 1.2612E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.753 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.352 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.7 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
