# Wide-angle lens, 4 elements, 2.553 mm, f/2.79

- lens: US8351135B2/example-2
- source: US8351135B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.553
- f_number: 2.79
- half_field_deg: 50.6
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.553 mm at f/2.79, with a half field of
50.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 169.8 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.116 | 2.497 | 1.5362 / 56 | element 1, asphere |
| 2 | -3.276 | 1.476 | air | asphere |
| 3 | infinity | 0.149 | air | stop |
| 4 | 5.549 | 2.3 | 1.5362 / 56 | element 2, asphere |
| 5 | -0.705 | 0.089 | air | asphere |
| 6 | -0.467 | 0.351 | 1.6381 / 23.2 | element 3, asphere |
| 7 | -0.748 | 0.094 | air | asphere |
| 8 | 2.944 | 0.7 | 1.5362 / 56 | element 4, asphere |
| 9 | 1.198 | 1.027 | air | asphere |
| 10 | infinity | 0.3 | 1.5182 / 64.1 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6081996 | 6.285661E-03 | 1.966354E-02 | -3.6029E-03 | -2.080988E-03 | 6.162299E-04 | 1.93363E-04 | -9.744897E-05 |
| 2 | -1.2289463 | 9.739649E-03 | 1.52362E-02 | -4.187003E-03 | -3.426067E-03 | 1.886967E-03 | -1.15282E-04 | -9.707888E-05 |
| 4 | 32.64977 | 5.10836E-02 | -2.917914E-01 | 4.529668E-01 | -1.01322E-01 | -4.905645E-01 | -2.741018E-02 | 5.646013E-01 |
| 5 | -4.382133 | 1.20484E-01 | -2.685104E-01 | -2.639177E-02 | 5.987114E-02 | 2.435392E-02 | -9.67433E-03 | -3.595936E-02 |
| 6 | -3.138252 | 1.906354E-01 | -4.377522E-01 | 1.110148E+00 | -1.919723E+00 | 2.033499E+00 | -1.25881E+00 | 4.045234E-01 |
| 7 | -4.230202 | 2.081562E-01 | -5.957247E-01 | 1.629386E+00 | -2.874384E+00 | 3.351828E+00 | -2.286318E+00 | 8.190361E-01 |
| 8 | -11.00011 | 1.475497E-01 | -3.114749E-01 | 4.455308E-01 | -7.727758E-01 | 8.625222E-01 | -5.134029E-01 | 1.575955E-01 |
| 9 | -1.07256099 | -1.334787E-01 | -9.181204E-02 | 7.157041E-02 | -2.907846E-02 | 1.109579E-02 | 2.010223E-03 | -3.018698E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 1.088451E-05 | 4.305125E-08 | 8.780913E-09 | -1.018979E-09 | -1.005938E-09 | 0 | 0 |
| 2 | 1.801423E-05 | -1.569166E-07 | -1.664448E-07 | -5.35346E-08 | 2.625384E-08 | 0 | 0 |
| 4 | -7.111765E-01 | 2.837444E-01 | 1.367736E+00 | -3.459931E-02 | -1.470105E+00 | 0 | 0 |
| 5 | 4.605455E-02 | -1.082159E-03 | -1.358049E-02 | -7.470502E-03 | 6.700324E-03 | 0 | 0 |
| 6 | -5.150894E-02 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.226978E-01 | 1.093076E-04 | 2.70037E-04 | 8.577017E-05 | 1.055193E-04 | -1.649584E-05 | -2.193369E-05 |
| 8 | -2.02704E-02 | -2.157256E-04 | -4.754865E-06 | 4.429574E-05 | 1.110386E-05 | 9.693166E-06 | 2.060412E-06 |
| 9 | 4.414414E-04 | -4.768385E-04 | 3.314526E-04 | -4.492814E-05 | 6.615712E-05 | -3.076384E-05 | -9.007137E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | -1.104703E-07 | 9.872884E-06 | 6.031608E-06 | -4.335315E-06 |
| 8 | -3.94755E-07 | -6.097012E-06 | 3.330207E-06 | -4.961011E-07 |
| 9 | 7.120269E-06 | -2.656497E-06 | 9.447924E-07 | -1.398644E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.553 | mm | 0.0102 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms, object distance, wavelength.
- The object distance is not printed; 169.8 mm from surface 1 gives the printed magnification
  0.01500. The printed K is 1 + the usual conic constant.
