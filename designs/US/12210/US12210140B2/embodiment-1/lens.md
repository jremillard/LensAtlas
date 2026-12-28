# Miniature camera lens, 6 elements, 3.256 mm, f/2.4

- lens: US12210140B2/embodiment-1
- source: US12210140B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.256
- f_number: 2.4
- half_field_deg: 38.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.256 mm at f/2.4, with a half field of
38.99 degrees.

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
- Half field: 38.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.029 | air | stop in the patent, stop |
| 2 | 2.916 | 0.524 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | -4.206 | 0.168 | air | 2 in the patent, asphere |
| 4 | 9.422 | 0.3 | 1.5964 / 28.48 | 3 in the patent, element 2, asphere |
| 5 | 2.246 | 0.212 | air | 4 in the patent, asphere |
| 6 | 5.168 | 0.663 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | -5.161 | 0.189 | air | 6 in the patent, asphere |
| 8 | -1.233 | 0.302 | 1.6573 / 20.47 | 7 in the patent, element 4, asphere |
| 9 | -2.119 | 0.097 | air | 8 in the patent, asphere |
| 10 | 2.103 | 0.578 | 1.5402 / 51.86 | 9 in the patent, element 5, asphere |
| 11 | -14.962 | 0.048 | air | 10 in the patent, asphere |
| 12 | 1.046 | 0.38 | 1.546 / 47.78 | 11 in the patent, element 6, asphere |
| 13 | 0.663 | 0.357 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.64 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.4857 | -7.0368E-02 | 3.8401E-01 | -5.3197E+00 | 3.7235E+01 | -1.6295E+02 | 4.4782E+02 | -7.54E+02 |
| 3 | 11.76 | -1.3103E-01 | 3.5531E-01 | -2.744E+00 | 1.433E+01 | -5.0018E+01 | 1.1114E+02 | -1.5004E+02 |
| 4 | 20.205 | -2.2162E-01 | 4.2755E-01 | -1.0316E+00 | 2.256E+00 | -4.7673E+00 | 9.1795E+00 | -1.229E+01 |
| 5 | 0.11611 | -2.5492E-01 | 5.4414E-01 | -1.7468E+00 | 5.1715E+00 | -1.2492E+01 | 2.0664E+01 | -2.1252E+01 |
| 6 | -7.1442 | -1.5143E-01 | 2.353E-01 | -7.1215E-01 | 1.562E+00 | -2.6562E+00 | 3.0211E+00 | -2.5967E+00 |
| 7 | 6.7377 | -3.3585E-01 | 8.5343E-01 | -2.2923E+00 | 4.5024E+00 | -6.2943E+00 | 6.0582E+00 | -3.9219E+00 |
| 8 | -0.0080725 | -4.2507E-01 | 2.6563E+00 | -7.9512E+00 | 1.6556E+01 | -2.3788E+01 | 2.2983E+01 | -1.4144E+01 |
| 9 | -0.47967 | -5.1978E-01 | 1.8397E+00 | -4.47E+00 | 7.8814E+00 | -9.6592E+00 | 7.8862E+00 | -4.0407E+00 |
| 10 | -18.054 | 1.9918E-01 | -4.4768E-01 | 4.5881E-01 | -2.3435E-01 | -1.3375E-02 | 7.0204E-02 | -3.1264E-02 |
| 11 | 18.421 | 4.8652E-01 | -1.1533E+00 | 1.5115E+00 | -1.2404E+00 | 6.5014E-01 | -2.1861E-01 | 4.5681E-02 |
| 12 | -3.9844 | -3.3382E-01 | -3.7192E-02 | 2.4266E-01 | -1.6652E-01 | 5.5004E-02 | -9.7167E-03 | 8.5431E-04 |
| 13 | -3.2221 | -2.7125E-01 | 2.0204E-01 | -1.0015E-01 | 3.134E-02 | -5.0792E-03 | 1.6729E-05 | 1.4046E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.1091E+02 | -2.8746E+02 |
| 3 | 1.1144E+02 | -3.4651E+01 |
| 4 | 9.2383E+00 | -2.8525E+00 |
| 5 | 1.2236E+01 | -2.9901E+00 |
| 6 | 1.73E+00 | -5.5113E-01 |
| 7 | 1.5445E+00 | -2.7245E-01 |
| 8 | 4.9657E+00 | -7.4801E-01 |
| 9 | 1.1657E+00 | -1.4345E-01 |
| 10 | 5.7292E-03 | -4.1847E-04 |
| 11 | -5.3974E-03 | 2.7561E-04 |
| 12 | -2.3811E-05 | -7.5544E-07 |
| 13 | -2.1685E-05 | 1.0917E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.256 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.302 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.023 | mm | 0.0402 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.935 | mm | 0.0395 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.195 | mm | 0.0416 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.454 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.104 | mm | 0.0408 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.995 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
