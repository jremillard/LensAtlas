# Wide-angle lens, 6 elements, 1.56 mm, f/2.15

- lens: US12761451B2/embodiment-7
- source: US12761451B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.15
- half_field_deg: 65.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.56 mm at f/2.15, with a half field of 65.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.319 | 0.371 | 1.511 / 56.8 | element 1, asphere |
| 2 | 0.8483 | 0.489 | air | asphere |
| 3 | 2.3973 | 0.89 | 1.686 / 18.4 | element 2, asphere |
| 4 | 3.542 | 0.167 | air | asphere |
| 5 | infinity | 0.021 | air | stop |
| 6 | 8.438 | 0.715 | 1.523 / 58.7 | element 3, asphere |
| 7 | -2.1231 | 0.2 | air | asphere |
| 8 | infinity | 0.191 | air |  |
| 9 | 6.9331 | 0.755 | 1.544 / 56 | element 4, asphere |
| 10 | -4.2928 | 0.155 | air | asphere |
| 11 | -0.8924 | 0.36 | 1.697 / 16.3 | element 5, asphere |
| 12 | -1.3769 | 0.03 | air | asphere |
| 13 | 1.0316 | 0.931 | 1.544 / 56 | element 6, asphere |
| 14 | 3.058 | 0.55 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.95708 | -4.9998068E-02 | 2.0020338E-02 | -3.4686916E-03 | 2.4356823E-04 | 0 | 0 | 0 |
| 2 | -0.952203 | -1.1628791E-01 | -2.8557219E-02 | -5.660709E-02 | 1.1717992E-01 | -3.8618873E-02 | 0 | 0 |
| 3 | -4.46639 | 2.6898816E-02 | -7.844636E-02 | 1.1009655E-01 | -3.0695358E-02 | -4.5218162E-03 | 0 | 0 |
| 4 | -23.5647 | 2.4291926E-01 | 2.1195322E-01 | 1.5201832E-01 | 2.0694272E-01 | 9.3999295E-01 | 0 | 0 |
| 6 | -6.78476 | 1.4306357E-01 | -1.5851677E-01 | 3.6393505E+00 | -1.9523966E+01 | 5.2474749E+01 | -5.5962825E+01 | 0 |
| 7 | -33.313 | -5.1805151E-01 | 1.5568122E+00 | -4.0744478E+00 | 7.0510162E+00 | -7.0668044E+00 | 3.2803554E+00 | 0 |
| 9 | 1 | -1.6484173E-01 | 2.8847043E-01 | -1.9779697E-01 | 5.5845124E-02 | 4.401139E-03 | -5.1395004E-03 | 0 |
| 10 | -9.22178 | -5.5573143E-01 | 1.1694051E+00 | -1.6826137E+00 | 1.5693647E+00 | -8.6858547E-01 | 2.6047735E-01 | -3.2581654E-02 |
| 11 | -0.878739 | 7.461816E-01 | -6.9251114E-01 | 3.4965726E-01 | -8.469987E-02 | -2.6882717E-02 | 3.0539672E-02 | -6.8150426E-03 |
| 12 | -0.643893 | 5.3338015E-01 | -4.7141305E-01 | 2.8543189E-01 | -1.3935639E-01 | 5.0653856E-02 | -1.0434088E-02 | 8.5934166E-04 |
| 13 | -1.08082 | -2.2238162E-01 | 1.1783361E-01 | -4.5572337E-02 | 9.3405529E-03 | -9.0183977E-04 | 2.924864E-05 | 4.0656482E-07 |
| 14 | -1.35987 | -3.9225459E-02 | 2.321506E-02 | -1.0994177E-02 | 2.8314865E-03 | -4.0849329E-04 | 2.9544185E-05 | -7.8193728E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.21 | mm | 0.0657 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
