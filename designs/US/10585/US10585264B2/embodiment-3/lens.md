# Miniature camera lens, 6 elements, 3.717 mm, f/1.8

- lens: US10585264B2/embodiment-3
- source: US10585264B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.717
- f_number: 1.8
- half_field_deg: 43.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.717 mm at f/1.8, with a half field of
43.38 degrees.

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
- Half field: 43.375 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.021 | air | stop in the patent, stop |
| 2 | 4.93 | 0.438 | 1.7049 / 67.25 | 1 in the patent, element 1, asphere |
| 3 | 6.186 | 0.054 | air | 2 in the patent, asphere |
| 4 | 5.125 | 0.827 | 1.6523 / 48.6 | 3 in the patent, element 2, asphere |
| 5 | -7.921 | 0.051 | air | 4 in the patent, asphere |
| 6 | -5.54 | 0.237 | 1.6052 / 65.3 | 5 in the patent, element 3, asphere |
| 7 | -2.428 | 0.164 | air | 6 in the patent, asphere |
| 8 | -1.621 | 0.244 | 1.615 / 25.3 | 7 in the patent, element 4, asphere |
| 9 | -7.624 | 0.177 | air | 8 in the patent, asphere |
| 10 | 5.029 | 0.535 | 1.544 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | -1.91 | 1.013 | air | 10 in the patent, asphere |
| 12 | -3.045 | 0.353 | 1.7167 / 40.88 | 11 in the patent, element 6, asphere |
| 13 | 3.501409 | 0.448 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.3152018 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6296 | -2.7620135E-02 | -1.1957216E-02 | -1.987303E-03 | -2.0651503E-02 | 2.9052934E-02 | -1.7417944E-02 | 2.786999E-03 |
| 3 | 25.935 | -1.9458243E-01 | 6.6257207E-02 | -3.092062E-02 | 7.795164E-03 | -4.207086E-03 | -3.667191E-03 | -5.12928E-04 |
| 4 | 17.203 | -1.9089987E-01 | 2.9222617E-02 | 1.175206E-02 | -2.3555804E-02 | 1.0108492E-02 | -1.116746E-02 | 9.24191E-04 |
| 5 | -90.732 | -9.2754989E-02 | -1.668011E-01 | 1.6924432E-01 | -5.1251925E-02 | 2.971418E-03 | -9.6521E-04 | 4.29693E-04 |
| 6 | 7.5289 | -5.618034E-02 | -1.7146437E-01 | 1.3564289E-01 | 2.941458E-03 | -9.630202E-03 | -3.190242E-03 | 1.15467E-03 |
| 7 | -2.5501 | -2.3275951E-02 | -8.0577852E-02 | 8.7654214E-02 | -1.6766202E-02 | 2.706728E-03 | -2.107818E-03 | 3.79195E-04 |
| 8 | -0.24586 | -1.4549747E-02 | 6.2318298E-02 | 2.9518368E-02 | -1.3081049E-02 | -5.301662E-03 | 2.290247E-03 | -1.05239E-04 |
| 9 | -8.1704 | -8.5518031E-02 | 7.6856874E-02 | -1.7685797E-02 | -1.344717E-03 | 7.48762E-04 | -2.17988E-04 | 1.11E-05 |
| 10 | 7.5771 | -4.6583585E-02 | 2.457282E-02 | -2.3008503E-02 | 6.374929E-03 | -1.063895E-03 | -1.92E-05 | 5.67E-05 |
| 11 | -0.37831 | 1.1592456E-01 | -3.4993261E-02 | 3.478448E-03 | 3.96321E-04 | -1.38113E-04 | 1.08078E-04 | 2.43E-05 |
| 12 | 0.17716 | 2.8619916E-02 | -5.2462016E-02 | 2.4841129E-02 | -7.271248E-03 | 9.16006E-04 | 1.46904E-04 | -3.81E-05 |
| 13 | -0.6875 | -4.8159771E-02 | 6.637598E-03 | -4.21513E-04 | -4.31E-05 | 1.14E-05 | -8.1E-07 | 1.25E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.717 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.375 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the Abbe number of surface 6 is 65.3, not 25.3. The patent prints 25.3.
  Of 24 patents in LensAtlas with this index, 17 print an Abbe number within 0.25 of 65.3. The focus
  for blue and red light (486 and 656 nm) then differs by 0.23 % of the focal length instead of 1.1
  %.
