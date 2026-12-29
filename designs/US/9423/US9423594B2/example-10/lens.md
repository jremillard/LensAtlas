# Miniature camera lens, 6 elements, 2.87 mm

- lens: US9423594B2/example-10
- source: US9423594B2
- example: Example 10, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.85
- half_field_deg: 46.3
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
- Half field: 46.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3871 | 0.44 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -3.0362 | 0.07 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.786 | 1.02 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.8961 | 0.08 | air | asphere |
| 6 | -1.256 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -10.3793 | 0.64 | air | asphere |
| 8 | -0.7268 | 0.41 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -1.0129 | 0.07 | air | asphere |
| 10 | 5.5017 | 0.54 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -2.5333 | 0.11 | air | asphere |
| 12 | 2.2907 | 0.5 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.0921 | 0.4 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.67160065 | 4.4865563E-03 | 7.4736534E-04 | -1.5678468E-03 | -3.2440985E-03 | -4.700401E-03 | 2.1420618E-03 | 1.8230422E-02 |
| 2 | -1.91114085 | -7.9320497E-04 | 1.0491292E-04 | 2.5410732E-03 | 1.0095846E-03 | -9.4824141E-02 | 3.2206656E-02 | 1.9815614E-01 |
| 4 | -23.326606 | -2.0630285E-02 | 2.5682304E-01 | -5.1582192E-01 | 4.2387273E-01 | -1.3763327E-01 | -4.8201815E-01 | 6.5081204E-01 |
| 5 | -0.51595169 | 2.0544964E-01 | -3.8867471E-02 | 1.2364476E-01 | -2.2689918E-01 | -1.0433465E-01 | 5.6211944E-02 | -1.1714831E-01 |
| 6 | -4.0254314 | 1.7603508E-01 | -2.2101556E-01 | 8.7057227E-02 | -3.2423992E-01 | -1.4269656E-01 | 2.6038497E-01 | -2.2525018E-02 |
| 7 | -5.5814038 | 1.2762986E-02 | -8.0020991E-02 | 4.3044321E-01 | -9.9508734E-01 | 8.6612817E-01 | -2.4470301E-01 | -2.6374438E-02 |
| 8 | -1.66227952 | -2.4669235E-01 | 1.0404499E+00 | -2.7758985E+00 | 4.3924467E+00 | -3.5183149E+00 | 1.008263E+00 | 3.6071114E-01 |
| 9 | -1.59354238 | -1.9274487E-01 | 7.2300116E-01 | -1.5726895E+00 | 1.7123294E+00 | -8.1848276E-01 | -5.6658229E-02 | 2.1309985E-01 |
| 10 | -1.26152803 | 3.0264627E-02 | -4.6584249E-02 | -9.2634701E-03 | -1.0249374E-03 | 5.1312643E-04 | 4.6359575E-04 | -4.9657011E-05 |
| 11 | -0.47442423 | 4.3931858E-02 | 3.0643761E-02 | -2.345954E-03 | -2.4619336E-03 | -1.1085884E-03 | -4.0290543E-04 | 7.8678406E-06 |
| 12 | -3.3204004 | 8.4484051E-02 | -5.3337725E-01 | 4.7501379E-01 | -1.3915288E-01 | -4.1007469E-02 | 4.2384546E-02 | -1.1343275E-02 |
| 13 | -7.9619741 | 1.1934148E-01 | -2.3855001E-01 | 1.1871491E-01 | 2.9556049E-02 | -6.0274196E-02 | 2.757116E-02 | -5.6029164E-03 |

| surface | A10 |
|---|---|
| 1 | -6.28818E-03 |
| 2 | -6.5219203E-02 |
| 4 | -2.271254E-01 |
| 5 | 2.6684435E-01 |
| 6 | 1.132509E-01 |
| 7 | 5.7502349E-03 |
| 8 | -2.2118667E-01 |
| 9 | -4.8503688E-02 |
| 10 | -8.5961448E-04 |
| 11 | 2.1633805E-04 |
| 12 | 1.0173625E-03 |
| 13 | 4.2791525E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.02 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
