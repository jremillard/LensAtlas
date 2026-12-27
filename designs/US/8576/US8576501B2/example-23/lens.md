# Miniature camera lens, 5 elements, 1.041 mm, f/2.77

- lens: US8576501B2/example-23
- source: US8576501B2
- example: Numerical Example 23, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.041
- f_number: 2.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system,
image pickup lens device, monitor camera, and digital apparatus". It has 5 elements and 9 aspheric
surfaces. The focal length is 1.041 mm at f/2.77.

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
- Field: not given in the lens table.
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
| 7 | infinity | 0.185 | air | stop, asphere |
| 8 | 2.259 | 1.235 | 1.53048 / 55.72 | element 4, asphere |
| 9 | -1.146 | 0.104 | air | asphere |
| 10 | -1.177 | 0.835 | 1.632 / 23.41 | element 5, asphere |
| 11 | -1.734 | 1.405 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -6.436 | -9.573E-03 | 1.6361E-04 | 1.7225E-05 | 1.6924E-06 | 1.4303E-07 |
| 4 | -0.68153 | -2.1902E-03 | 6.0297E-05 | 1.6131E-05 | 2.1546E-06 | 0 |
| 5 | 0 | 2.1181E-03 | -1.0224E-04 | -2.5155E-05 | -3.9136E-06 | 0 |
| 6 | -2.1265 | 1.4057E-01 | -9.1253E-02 | 2.4765E-02 | -1.9462E-03 | -1.1036E-04 |
| 7 | 0 | -1.2067E-02 | 3.191E-03 | -3.8091E-03 | 2.0015E-03 | -3.2495E-04 |
| 8 | 0 | 1.8176E-02 | -1.1139E-02 | 2.3137E-02 | -1.4515E-02 | 2.8361E-03 |
| 9 | -2 | -2.3805E-01 | 3.0744E-01 | -2.4977E-01 | 1.294E-02 | 0 |
| 10 | 0 | -9.0214E-02 | 2.0175E-01 | -2.1783E-01 | 1.0648E-01 | -1.7154E-02 |
| 11 | -2 | -3.5627E-03 | -4.5454E-02 | 4.0068E-02 | -1.0784E-02 | 1.1365E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.041 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.829 | mm | 0.00732 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
