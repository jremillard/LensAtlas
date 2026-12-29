# Miniature camera lens, 6 elements, 2.87 mm

- lens: US9423594B2/example-6
- source: US9423594B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.85
- half_field_deg: 48.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.87 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.1978 | 0.33 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -3.1547 | 0.11 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.7921 | 0.99 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.9454 | 0.08 | air | asphere |
| 6 | -1.57 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -19.4407 | 0.69 | air | asphere |
| 8 | -0.6378 | 0.41 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -1.0182 | 0.07 | air | asphere |
| 10 | 3.6516 | 0.43 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -15.1938 | 0.09 | air | asphere |
| 12 | 1.5656 | 0.66 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.4105 | 0.4 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.65422394 | 4.187878E-03 | 3.0795604E-03 | -2.1210838E-03 | -2.0065687E-03 | -2.4319703E-03 | -1.1465344E-02 | 5.3078062E-02 |
| 2 | -1.99999103 | 1.901442E-03 | -3.7325999E-03 | -5.9240945E-03 | -6.082084E-03 | -5.4265593E-02 | 1.2939429E-01 | 2.6579052E-01 |
| 4 | -24.178071 | -2.2030522E-02 | 2.3742123E-01 | -5.1449577E-01 | 4.346016E-01 | -1.1553661E-01 | -4.9400522E-01 | 5.9947227E-01 |
| 5 | -0.38384146 | 1.95796E-01 | -3.4691883E-02 | 1.1940124E-01 | -2.288377E-01 | -1.0207889E-01 | 6.5027237E-02 | -1.0508358E-01 |
| 6 | -6.5561305 | 1.6009172E-01 | -1.9472849E-01 | 8.8301735E-02 | -3.2352834E-01 | -1.4110103E-01 | 2.6202308E-01 | -2.3630906E-02 |
| 7 | -11.000043 | 3.5032035E-02 | -9.2419943E-02 | 4.3132188E-01 | -9.946864E-01 | 8.6529745E-01 | -2.4673668E-01 | -2.8423758E-02 |
| 8 | -1.52679461 | -2.5823448E-01 | 1.1209691E+00 | -3.1315995E+00 | 5.0958125E+00 | -4.2062939E+00 | 1.2417172E+00 | 4.5784227E-01 |
| 9 | -1.38009873 | -2.7095483E-01 | 7.9888559E-01 | -1.7678664E+00 | 1.9873286E+00 | -9.784362E-01 | -6.9728809E-02 | 2.7042538E-01 |
| 10 | -0.09770681 | 6.515349E-02 | -5.274058E-02 | -1.2613054E-02 | -1.1815205E-03 | 6.2734043E-04 | 7.3093448E-04 | 1.899215E-04 |
| 11 | -0.03048648 | 7.4557647E-02 | -3.5421555E-03 | -6.8401189E-03 | -3.0351447E-03 | -1.1341709E-03 | -3.7089672E-04 | 3.8087964E-05 |
| 12 | -3.2523553 | 1.0017989E-01 | -5.3436981E-01 | 4.7260562E-01 | -1.39708E-01 | -4.1051194E-02 | 4.2399746E-02 | -1.1326066E-02 |
| 13 | -9.2142571 | 1.4107604E-01 | -2.4696283E-01 | 1.1846423E-01 | 2.9981791E-02 | -6.0210235E-02 | 2.7558842E-02 | -5.6004003E-03 |

| surface | A10 |
|---|---|
| 1 | -2.8676558E-02 |
| 2 | -3.3729435E-01 |
| 4 | -1.758946E-01 |
| 5 | 2.6602797E-01 |
| 6 | 1.0477994E-01 |
| 7 | 5.4052003E-03 |
| 8 | -2.8912667E-01 |
| 9 | -6.3331159E-02 |
| 10 | -7.6497789E-04 |
| 11 | 2.3736216E-04 |
| 12 | 1.0312424E-03 |
| 13 | 4.2432141E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.99 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
