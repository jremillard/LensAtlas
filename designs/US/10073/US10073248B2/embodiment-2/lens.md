# Wide-angle lens, 6 elements, 2 mm, f/2.65

- lens: US10073248B2/embodiment-2
- source: US10073248B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2.65
- half_field_deg: 58.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2 mm at f/2.65, with a half field of 58.1 degrees.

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
- Half field: 58.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.147 | 0.661 | 1.544 / 56 | element 1, asphere |
| 2 | 2.363 | 0.268 | air | asphere |
| 3 | 4.36 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 4 | 3.746 | 0.046 | air | asphere |
| 5 | infinity | 0.043 | air | stop |
| 6 | 11.795 | 0.501 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.349 | 0.191 | air | asphere |
| 8 | 2.944 | 1.028 | 1.515 / 56.5 | element 4, asphere |
| 9 | -0.871 | 0.101 | air | asphere |
| 10 | -0.589 | 0.28 | 1.66 / 20.4 | element 5, asphere |
| 11 | -1.136 | 0.447 | air | asphere |
| 12 | 1.144 | 0.32 | 1.544 / 56 | element 6, asphere |
| 13 | 0.763 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.218 | 1.9089E-01 | -1.1728E-01 | 7.8314E-02 | -3.3187E-02 | 8.3022E-03 | -6.9844E-04 | 0 |
| 2 | -22.722 | 7.8168E-01 | -1.2397E+00 | 9.2851E+00 | -4.1249E+01 | 1.032E+02 | -1.0466E+02 | 0 |
| 3 | -7.0644 | -3.5301E-02 | -4.4748E-01 | -2.5981E-01 | -2.8863E+00 | 0 | 0 | 0 |
| 4 | -74.832 | 1.749E-01 | -4.5047E-01 | -1.7978E+00 | 1.7464E+01 | -3.9514E+01 | 0 | 0 |
| 6 | -81.432 | -8.552E-02 | 6.2579E-01 | -5.5398E+00 | 3.0866E+01 | -6.7689E+01 | 5.3748E+01 | 0 |
| 7 | 1.4757 | -3.6828E-01 | 4.3016E-01 | -2.4298E-01 | -4.5643E-01 | 1.2199E+00 | 2.4356E+00 | 0 |
| 8 | -40.051 | -1.2875E-01 | 7.6883E-02 | 1.054E-01 | -4.8941E-01 | 7.5557E-01 | -3.5646E-01 | 0 |
| 9 | -0.54855 | 7.5853E-01 | -2.9715E+00 | 6.6208E+00 | -7.8811E+00 | 4.6938E+00 | -1.0551E+00 | 0 |
| 10 | -1.4353 | 1.0442E+00 | -4.5569E+00 | 1.103E+01 | -1.4591E+01 | 1.0523E+01 | -3.8935E+00 | 5.8532E-01 |
| 11 | -0.96885 | 3.4811E-01 | -6.8802E-01 | 1.1932E+00 | -9.3139E-01 | 3.2218E-01 | -3.4165E-02 | -2.9306E-03 |
| 12 | -1.7358 | -7.2158E-01 | 4.3579E-01 | -4.9462E-01 | 5.635E-01 | -3.2377E-01 | 8.9925E-02 | -9.9447E-03 |
| 13 | -1.6957 | -5.4693E-01 | 4.597E-01 | -2.6785E-01 | 1.0582E-01 | -2.6666E-02 | 3.8329E-03 | -2.3834E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -47.02 | mm | 0.376 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
