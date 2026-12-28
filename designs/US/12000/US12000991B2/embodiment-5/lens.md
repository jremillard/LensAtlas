# Wide-angle lens, 5 elements, 1.55 mm, f/2.39

- lens: US12000991B2/embodiment-5
- source: US12000991B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 2.39
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.55 mm at f/2.39, with a half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.9927 | 0.443 | 1.529 / 58 | element 1, asphere |
| 2 | 1.0218 | 0.689 | air | asphere |
| 3 | 1.3763 | 0.723 | 1.587 / 28.3 | element 2, asphere |
| 4 | 2.7967 | 0.195 | air | asphere |
| 5 | infinity | -0.032 | air | stop |
| 6 | 2.6665 | 0.54 | 1.529 / 58 | element 3, asphere |
| 7 | -1.3476 | 0.102 | air | asphere |
| 8 | infinity | 0.262 | air |  |
| 9 | -169.4915 | 0.313 | 1.701 / 14.9 | element 4, asphere |
| 10 | 1.8938 | 0.228 | air | asphere |
| 11 | 0.8967 | 0.852 | 1.529 / 58 | element 5, asphere |
| 12 | 2.2376 | 0.497 | air | asphere |
| 13 | infinity | 0.145 | 1.517 / 64.2 |  |
| 14 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 8.9007E-02 | -5.15751E-02 | 2.22693E-02 | -6.54343E-03 | 1.2732E-03 | -1.46388E-04 | 7.58541E-06 |
| 2 | -0.71438 | 3.49799E-02 | 5.17732E-02 | -2.35633E-01 | 1.50815E-01 | -2.23717E-02 | -1.59791E-02 | 7.83378E-03 |
| 3 | -4.83802 | 1.19649E-02 | -1.45188E-01 | -4.07409E-01 | 9.07974E-01 | -6.09317E-01 | 1.4096E-01 | 0 |
| 4 | 22.0185 | -9.14536E-02 | -2.02046E-01 | 2.34022E+00 | -6.49854E+00 | 1.23687E+01 | 0 | 0 |
| 6 | -2.35356 | 2.7791E-02 | 4.28263E-01 | -2.2098E+00 | 9.52317E+00 | -1.14483E+01 | 4.10448E+00 | 0 |
| 7 | 1.13669 | -1.21496E-01 | -9.5883E-01 | 1.19303E+01 | -7.59646E+01 | 2.64621E+02 | -4.74426E+02 | 3.59057E+02 |
| 9 | 0 | -1.14658E+00 | 6.95507E+00 | -5.21827E+01 | 2.678E+02 | -9.24366E+02 | 2.03594E+03 | -2.70138E+03 |
| 10 | -73.604 | -6.04711E-01 | 1.49296E+00 | -3.03445E+00 | 3.88143E+00 | -3.02551E+00 | 1.2985E+00 | -2.28626E-01 |
| 11 | -7.57152 | -1.07681E-01 | 1.23922E-01 | -8.87316E-02 | 4.08512E-02 | -1.22667E-02 | 2.35478E-03 | -2.76418E-04 |
| 12 | -1.03818 | -1.99268E-01 | 1.575E-01 | -9.9485E-02 | 4.81116E-02 | -1.71957E-02 | 4.32886E-03 | -7.31425E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | -7.73613E-04 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 9 | 1.90531E+03 | -5.18613E+02 | 0 |
| 10 | 0 | 0 | 0 |
| 11 | 1.80511E-05 | -5.03994E-07 | 0 |
| 12 | 7.77586E-05 | -4.64047E-06 | 1.17196E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0062 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.67 | mm | 0.0214 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
