# Camera lens, 6 elements, 1.05 mm

- lens: US9019634B2/example-10
- source: US9019634B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.05
- f_number: 2
- half_field_deg: 101.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.05 mm.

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
- Half field: 101.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.078 | 1.0001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.5849 | 2.41053 | air |  |
| 3 | -8.6418 | 1.00002 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.7529 | 1.55171 | air | asphere |
| 5 | -17.3481 | 1.30033 | 1.6336 / 23.6 | element 3, asphere |
| 6 | -3.9473 | 0.67095 | air | asphere |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 3.2492 | 2.00649 | 1.755 / 52.3 | element 4 |
| 9 | -3.1835 | 0.40414 | air |  |
| 10 | -2.2631 | 0.60198 | 1.9229 / 18.9 | element 5 |
| 11 | 9.2061 | 0.10004 | air |  |
| 12 | 2.8017 | 1.50009 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.9654 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.12508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.264099E-02 | 9.8674636E-03 | 9.4672569E-04 | -3.2037994E-03 | 3.0629965E-05 | 1.5570189E-04 |
| 4 | -1 | 1.0116639E-02 | 3.0225304E-02 | 2.1775019E-02 | 9.0362897E-03 | -2.4509923E-03 | -6.0958646E-03 |
| 5 | -1 | 6.9279135E-03 | -4.9059337E-03 | 2.6546955E-03 | 4.3318198E-03 | 1.4690108E-03 | -2.8401252E-03 |
| 6 | -1 | -2.6611278E-03 | 4.0795282E-03 | -2.472043E-04 | -2.8088451E-04 | -1.6063163E-04 | -4.260208E-05 |
| 12 | -1 | -2.5049753E-02 | -5.8822184E-03 | 5.5505889E-03 | 2.7285266E-03 | 3.2719457E-04 | 2.9205341E-04 |
| 13 | -1 | -5.9254798E-03 | 2.9919005E-02 | 6.5599273E-04 | -4.029506E-03 | -2.7386507E-04 | 3.5738004E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.05 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Surface 12, A7: the exponent and the next number run together in the text, so its sign is not
  certain. The plus sign is used: the light spot is about 3 times smaller with it than with a minus
  sign.
