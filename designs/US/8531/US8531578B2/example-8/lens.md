# Wide-angle lens, 4 elements, 0.599 mm, f/2.75

- lens: US8531578B2/example-8
- source: US8531578B2
- example: Example 8, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.599
- f_number: 2.75
- half_field_deg: 103.39
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide angle optical system, imaging
lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric surfaces. The
focal length is 0.599 mm at f/2.75, with a half field of 103.39 degrees.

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
- Half field: 103.387 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.12 | 1.4 | 1.898 / 34.01 | element 1 |
| 2 | 4.206 | 2.648 | air |  |
| 3 | 5.115 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 0.689 | 1.042 | air | asphere |
| 5 | 2.432 | 1.603 | 2.0017 / 20.64 | element 3, asphere |
| 6 | 39.577 | 0.662 | air | asphere |
| 7 | infinity | 0.391 | air | stop |
| 8 | 3.773 | 1.867 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -0.847 | 0.5 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -8.9708 | -8.5404E-03 | 1.6037E-04 | 1.7163E-05 | 1.8196E-06 | -1.6486E-07 |
| 4 | -2.0582 | 1.4364E-01 | -9.2621E-02 | 2.4919E-02 | -1.8777E-03 | -1.2094E-04 |
| 5 | 0 | -8.1504E-03 | 2.8126E-03 | -3.3407E-03 | 2.02E-03 | -3.401E-04 |
| 6 | 0 | 1.4359E-02 | -9.5648E-03 | 2.2659E-02 | -1.4797E-02 | 2.8253E-03 |
| 8 | 0 | -9.4837E-02 | 1.8112E-01 | -1.9637E-01 | 9.9926E-02 | -1.927E-02 |
| 9 | -2 | -6.5541E-03 | -4.3145E-02 | 3.7525E-02 | -1.0082E-02 | 6.7158E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.599 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.349 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.068 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
