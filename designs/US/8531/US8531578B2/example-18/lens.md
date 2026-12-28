# Wide-angle lens, 4 elements, 0.855 mm, f/2.79

- lens: US8531578B2/example-18
- source: US8531578B2
- example: Example 18, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.855
- f_number: 2.79
- half_field_deg: 103.98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.855 mm at f/2.79, with a half field of 103.98 degrees.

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
- Half field: 103.981 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.904 | 1.4 | 1.883 / 40.81 | element 1 |
| 2 | 4.45 | 2.69 | air |  |
| 3 | -93.715 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.037 | 1.06 | air | asphere |
| 5 | 2.407 | 1.433 | 2.0017 / 20.64 | element 3, asphere |
| 6 | 150.42 | 0.643 | air | asphere |
| 7 | infinity | 0.539 | air | stop |
| 8 | 2.865 | 1.747 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.239 | 0.5 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -5 | 7.2028E-05 | -4.7541E-05 | -4.9807E-06 | 1.0917E-06 | -4.1925E-08 |
| 4 | -2.6295 | 1.6884E-01 | -9.2907E-02 | 2.4144E-02 | -1.467E-03 | -2.3485E-04 |
| 5 | 0 | -6.6165E-03 | -8.9634E-03 | 1.1261E-03 | 1.8961E-03 | -5.1884E-04 |
| 6 | 0 | -6.075E-03 | -4.9882E-04 | 1.9403E-02 | -1.4315E-02 | 2.7769E-03 |
| 8 | 0 | -9.7847E-02 | 1.3276E-01 | -1.0979E-01 | 4.5566E-02 | -7.8168E-03 |
| 9 | -2 | -9.815E-03 | -9.7246E-03 | 2.4119E-02 | -9.2684E-03 | 1.0023E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.855 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.362 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 2.068 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
