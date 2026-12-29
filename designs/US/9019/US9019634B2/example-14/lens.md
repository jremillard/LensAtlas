# Camera lens, 6 elements, 0.98 mm

- lens: US9019634B2/example-14
- source: US9019634B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2
- half_field_deg: 104
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 0.98 mm.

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
- Half field: 104 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3963 | 1.65018 | 1.883 / 40.8 | element 1 |
| 2 | 4.2083 | 2.99994 | air |  |
| 3 | 27.3125 | 1.08708 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.4325 | 1.69437 | air | asphere |
| 5 | -20.3608 | 1.87048 | 1.6335 / 23.6 | element 3, asphere |
| 6 | -4.6215 | 0.85933 | air | asphere |
| 7 | infinity | 0.22006 | air | stop |
| 8 | 3.803 | 2.38955 | 1.6779 / 55.3 | element 4 |
| 9 | -3.756 | 0.43851 | air |  |
| 10 | -2.9681 | 0.69014 | 1.9229 / 18.9 | element 5 |
| 11 | 10.9073 | 0.16461 | air |  |
| 12 | 3.3067 | 1.8543 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.9013 | 0 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.19995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.5199344E-03 | -4.5767913E-04 | -5.9666256E-04 | -1.1240736E-04 | 2.4188715E-04 | -7.4207454E-05 |
| 4 | -1 | -1.1380017E-02 | -9.8252471E-04 | 1.3745292E-03 | 3.80519E-03 | 8.2004911E-04 | -4.8110527E-04 |
| 5 | -1 | -8.2955667E-04 | -2.8594539E-03 | 6.1086088E-04 | 1.3165747E-03 | 6.4247393E-04 | -4.0541629E-06 |
| 6 | -1 | -9.8597186E-03 | 6.2879381E-03 | 8.4179728E-04 | -1.1739429E-03 | -7.5366509E-04 | 6.0273236E-04 |
| 12 | -1 | -4.8369955E-03 | -4.8874721E-03 | 5.8142545E-04 | 1.3714685E-03 | 5.7983922E-04 | -1.3192975E-04 |
| 13 | -1 | 9.9848537E-03 | 1.3609662E-02 | 2.5823992E-03 | 1.8445168E-05 | 5.5624718E-05 | 4.2254966E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.4 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
