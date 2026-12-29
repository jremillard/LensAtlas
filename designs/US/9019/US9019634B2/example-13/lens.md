# Camera lens, 6 elements, 0.98 mm

- lens: US9019634B2/example-13
- source: US9019634B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 2
- half_field_deg: 103.9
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
- Half field: 103.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.4108 | 1.65017 | 1.883 / 40.8 | element 1 |
| 2 | 4.221 | 2.99994 | air |  |
| 3 | 26.9795 | 1.08895 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.4324 | 1.74913 | air | asphere |
| 5 | -20.803 | 1.8704 | 1.6335 / 23.6 | element 3, asphere |
| 6 | -4.6173 | 0.8809 | air | asphere |
| 7 | infinity | 0.22004 | air | stop |
| 8 | 3.801 | 2.39372 | 1.6779 / 55.3 | element 4 |
| 9 | -3.7756 | 0.43913 | air |  |
| 10 | -2.9576 | 0.69143 | 1.9229 / 18.9 | element 5 |
| 11 | 10.808 | 0.1647 | air |  |
| 12 | 3.3054 | 1.88014 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.9183 | 2.19961 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.00045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.3600789E-03 | -4.9566783E-04 | -6.0617245E-04 | -1.1418766E-04 | 2.3880621E-04 | -7.099183E-05 |
| 4 | -1 | -1.0005303E-02 | -1.0185862E-03 | 1.1874268E-03 | 3.6890752E-03 | 7.8096094E-04 | -4.7291234E-04 |
| 5 | -1 | -8.6920852E-04 | -2.8453992E-03 | 5.924204E-04 | 1.2820077E-03 | 6.0342051E-04 | -4.4211263E-05 |
| 6 | -1 | -9.9929881E-03 | 6.3050145E-03 | 8.3431424E-04 | -1.2058447E-03 | -7.8286597E-04 | 5.8830193E-04 |
| 12 | -1 | -4.7546954E-03 | -4.8877353E-03 | 5.7101388E-04 | 1.367224E-03 | 5.7840065E-04 | -1.3700312E-04 |
| 13 | -1 | 9.6379755E-03 | 1.3486884E-02 | 2.5672676E-03 | 1.8558555E-05 | 5.1177438E-05 | 4.1403857E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
