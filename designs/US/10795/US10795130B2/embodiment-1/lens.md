# Miniature camera lens, 6 elements, 4.276 mm, f/1.9

- lens: US10795130B2/embodiment-1
- source: US10795130B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.276
- f_number: 1.9
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.276 mm at f/1.9, with a half field of
39.4 degrees.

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
- Half field: 39.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.299 | air | stop in the patent, stop |
| 2 | 2 | 0.431 | 1.7087 / 70 | 1 in the patent, element 1, asphere |
| 3 | 3.112 | 0.116 | air | 2 in the patent, asphere |
| 4 | 6.215 | 0.497 | 1.5894 / 70 | 3 in the patent, element 2, asphere |
| 5 | 38.087 | 0.038 | air | 4 in the patent, asphere |
| 6 | 7.08 | 0.457 | 1.793 / 29.55 | 5 in the patent, element 3, asphere |
| 7 | 2.931 | 0.207 | air | 6 in the patent, asphere |
| 8 | 8.018 | 0.384 | 1.6448 / 70 | 7 in the patent, element 4, asphere |
| 9 | -11.119 | 0.44 | air | 8 in the patent, asphere |
| 10 | -3.61 | 0.356 | 1.5112 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.295 | 0.247 | air | 10 in the patent, asphere |
| 12 | 1.292 | 0.789 | 1.5371 / 40 | 11 in the patent, element 6, asphere |
| 13 | 1.196 | 0.609 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.605 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13041 | -1.1551766E-02 | 6.312905E-03 | -1.2856115E-02 | 1.4516885E-02 | -9.712301E-03 | 3.974685E-03 | -1.077811E-03 |
| 3 | 3.3466 | -2.3617452E-02 | -4.6996642E-02 | 3.9480026E-02 | 6.617722E-03 | -1.2903405E-02 | 3.413544E-03 | -1.653825E-03 |
| 4 | 7.3279 | 2.1930122E-02 | -3.4852294E-02 | 6.396505E-03 | 4.3588142E-02 | -2.4223254E-02 | -1.010027E-03 | -2.01988E-05 |
| 5 | -1069.2 | -1.6546152E-02 | 1.3802686E-02 | -1.2661605E-01 | 7.4844564E-02 | 1.4820738E-02 | -1.4801058E-02 | 2.13444E-04 |
| 6 | 16.202 | -1.0981626E-01 | 4.981306E-03 | -3.7701143E-02 | -3.2440329E-02 | 8.6490977E-02 | -3.1245398E-02 | 2.73105E-04 |
| 7 | -17.504 | -9.325327E-03 | 3.506024E-02 | -1.3274647E-01 | 1.949593E-01 | -1.2979639E-01 | 3.2856749E-02 | 7.25347E-04 |
| 8 | -63.207 | -2.4208796E-02 | -5.590425E-03 | 6.8145361E-02 | -6.1577835E-02 | -2.828474E-03 | 2.6847947E-02 | -1.0299911E-02 |
| 9 | 55.736 | -1.707267E-02 | -7.4423989E-02 | 1.2767397E-01 | -9.7311529E-02 | 4.166134E-02 | -7.301194E-03 | -1.60928E-04 |
| 10 | -53.334 | 1.0069146E-01 | -2.9434602E-01 | 3.9506429E-01 | -4.3802289E-01 | 3.0501015E-01 | -1.1608906E-01 | 1.800371E-02 |
| 11 | 10.389 | -1.1205699E-01 | 2.0815802E-01 | -2.6258875E-01 | 1.746396E-01 | -6.516633E-02 | 1.27E-02 | -9.79E-04 |
| 12 | -7.0389 | -1.1205699E-01 | 2.9244652E-02 | -3.473537E-03 | 4.14356E-05 | 4.62E-05 | 2.66E-06 | -1.04E-06 |
| 13 | -4.6847 | -1.2739673E-01 | 1.7568946E-02 | -2.727595E-03 | 1.79707E-04 | 2.34E-06 | -7.32E-07 | 1.49E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.276 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.395 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
