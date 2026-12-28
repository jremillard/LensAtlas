# Camera lens, 5 elements, 15.26 mm, f/2.9

- lens: US12730281B2/embodiment-11
- source: US12730281B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.26
- f_number: 2.9
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 5 elements and 9 aspheric surfaces. The focal
length is 15.26 mm at f/2.9, with a half field of 15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.441 | air | stop |
| 2 | 6.6065 | 1.25 | 1.749 / 35 | element 1, asphere |
| 3 | -8.5286 | 0.448 | air | asphere |
| 4 | -6.5992 | 0.3 | 1.587 / 28.3 | element 2, asphere |
| 5 | 34.1627 | 0.22 | air | asphere |
| 6 | -30.5135 | 0.29 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.3741 | 0.322 | air | asphere |
| 8 | 12.5 | 0.52 | 1.566 / 37.4 | element 4, asphere |
| 9 | -10.4485 | 0.04 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | 33.3333 | 15.9 | 1.545 / 56.1 | element 5 |
| 12 | 28.5714 | 0.376 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.23593 | -5.0447018E-04 | 5.7833844E-04 | -1.2244163E-04 | -1.0870022E-05 | 8.6575782E-06 | -1.7469044E-06 | 1.6530189E-07 |
| 3 | 2.60517 | 3.37348E-03 | 6.3669533E-03 | -4.4126079E-03 | 1.536372E-03 | -3.3583205E-04 | 4.7624731E-05 | -4.2716176E-06 |
| 4 | -44.344 | 4.8272615E-03 | 3.0353694E-02 | -3.6937927E-02 | 2.221583E-02 | -8.9537013E-03 | 2.6111999E-03 | -5.5383005E-04 |
| 5 | 0 | 2.6669357E-02 | -5.7241762E-04 | -1.2318481E-02 | 3.3115498E-03 | 2.1982566E-03 | -1.8722585E-03 | 6.6069338E-04 |
| 6 | 0 | -2.3628347E-02 | 1.6321275E-02 | -9.0823911E-03 | 1.774126E-03 | 1.8857121E-03 | -1.715042E-03 | 6.8263691E-04 |
| 7 | -4.70641 | -5.5012654E-02 | 4.9682124E-02 | -3.3321537E-02 | 1.7267957E-02 | -5.8470928E-03 | 1.1459633E-03 | -1.0664394E-04 |
| 8 | 0 | -2.9636457E-02 | 2.0126902E-02 | -6.2351824E-03 | -2.5301493E-03 | 3.505686E-03 | -1.5930991E-03 | 3.7932099E-04 |
| 9 | -9.36895 | -3.3504694E-03 | 3.0156045E-03 | 1.9940955E-03 | -3.6127657E-03 | 2.3512861E-03 | -8.4483483E-04 | 1.771025E-04 |
| 12 | 0 | -2.2718915E-04 | 1.9346689E-05 | -1.5602335E-06 | 4.0594186E-08 | -1.5298984E-09 | 0 | 0 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -7.0654504E-09 | 6.8788236E-11 | 0 | 0 |
| 3 | 2.2065419E-07 | -5.0175025E-09 | 0 | 0 |
| 4 | 8.2998932E-05 | -8.2897177E-06 | 4.9304183E-07 | -1.3166395E-08 |
| 5 | -1.366762E-04 | 1.7202073E-05 | -1.2247322E-06 | 3.801035E-08 |
| 6 | -1.5715987E-04 | 2.1521425E-05 | -1.6308014E-06 | 5.2836517E-08 |
| 7 | 9.7540043E-07 | 3.6491952E-07 | 0 | 0 |
| 8 | -4.7020244E-05 | 2.390277E-06 | 0 | 0 |
| 9 | -2.0212191E-05 | 9.6834472E-07 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.26 | mm | 0.061 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.39 | mm | 0.0751 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.14 | mm | 0.0811 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2064.74 | mm | 16.5 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
