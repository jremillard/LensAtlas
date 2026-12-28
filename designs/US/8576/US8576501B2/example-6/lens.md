# Wide-angle lens, 4 elements, 1.122 mm, f/2.79

- lens: US8576501B2/example-6
- source: US8576501B2
- example: Numerical Example 6, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.122
- f_number: 2.79
- half_field_deg: 104.16
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, image
pickup lens device, monitor camera, and digital apparatus". It has 4 elements and 6 aspheric
surfaces. The focal length is 1.122 mm at f/2.79, with a half field of 104.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 104.156 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.723 | 1.4 | 1.883 / 40.81 | element 1 |
| 2 | 4.376 | 2.824 | air |  |
| 3 | 11.328 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.06 | 1.144 | air | asphere |
| 5 | 1.997 | 1.87 | 1.632 / 23.41 | element 3, asphere |
| 6 | -10.601 | 0.479 | air | asphere |
| 7 | infinity | 0.881 | air | stop |
| 8 | 3.921 | 1.973 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.761 | 1.024 | air | asphere |
| 10 | infinity | 0.5 | 1.564 / 47 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -28.612 | -2.035E-03 | -1.6746E-04 | 7.2034E-06 | 1.3033E-06 | -7.3695E-08 |
| 4 | -2 | 1.1433E-01 | -4.2316E-02 | 5.118E-03 | 4.1021E-04 | -1.0701E-04 |
| 5 | 0 | -3.0906E-03 | -3.3491E-03 | -2.9631E-03 | 1.8309E-03 | -3.3866E-04 |
| 6 | 0 | 1.687E-02 | -1.1841E-03 | 4.9275E-03 | -5.8262E-03 | 1.7245E-03 |
| 8 | 0 | -3.2047E-02 | 2.2974E-02 | -1.072E-02 | 2.7148E-03 | -3.1166E-04 |
| 9 | -2 | -2.4097E-03 | 1.8993E-03 | 1.5419E-03 | -3.7264E-04 | 9.0955E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.122 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.891 | mm | 0.00756 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.757 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
