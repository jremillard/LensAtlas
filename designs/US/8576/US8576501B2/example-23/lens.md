# Wide-angle lens, 5 elements, 1.041 mm, f/2.77

- lens: US8576501B2/example-23
- source: US8576501B2
- example: Numerical Example 23, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.041
- f_number: 2.77
- half_field_deg: 101.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, image
pickup lens device, monitor camera, and digital apparatus". It has 5 elements and 8 aspheric
surfaces. The focal length is 1.041 mm at f/2.77, with a half field of 101.05 degrees.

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
- Half field: 101.046 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.907 | 0.9 | 1.83481 / 42.72 | element 1 |
| 2 | 2.97 | 2.09 | air |  |
| 3 | -5.962 | 0.8 | 1.53048 / 55.72 | element 2, asphere |
| 4 | 1.227 | 0.532 | air | asphere |
| 5 | 1.718 | 1.512 | 1.632 / 23.41 | element 3, asphere |
| 6 | -23.53 | 0.563 | air | asphere |
| 7 | infinity | 0.185 | air | stop |
| 8 | 2.259 | 1.235 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.146 | 0.104 | air | asphere |
| 10 | -1.177 | 0.835 | 1.632 / 23.41 | element 5, asphere |
| 11 | -1.734 | 1.405 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -5.4 | 2.8771E-02 | -7.8527E-03 | 9.4066E-04 | -4.4711E-05 |
| 4 | -0.68153 | 1.4988E-01 | -3.2758E-02 | -7.1048E-03 | -9.5885E-04 |
| 5 | 0 | 4.3673E-02 | -9.2153E-03 | 5.5391E-03 | 0 |
| 6 | 0 | 6.3011E-02 | -5.1472E-03 | 4.8585E-02 | 0 |
| 8 | 0 | 4.4922E-03 | 2.6549E-02 | 1.3687E-02 | -5.5592E-02 |
| 9 | -2 | -2.3805E-01 | 3.0744E-01 | -2.4977E-01 | 1.294E-02 |
| 10 | 0 | -2.9744E-01 | 5.1914E-01 | -2.5916E-01 | -3.572E-02 |
| 11 | 0 | -6.5775E-02 | 6.7541E-02 | 1.7684E-02 | -7.9193E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.041 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.829 | mm | 0.00732 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Image height 2.11 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
