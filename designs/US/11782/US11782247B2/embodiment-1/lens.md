# Miniature camera lens, 5 elements, 3.592 mm, f/2

- lens: US11782247B2/embodiment-1
- source: US11782247B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.592
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.592 mm at f/2, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.32 | air | stop in the patent, stop |
| 2 | 1.251 | 0.615 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 9.368 | 0.061 | air | 2 in the patent, asphere |
| 4 | -26.151 | 0.225 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 4.845 | 0.289 | air | 4 in the patent, asphere |
| 6 | 13.276 | 0.273 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | 10.572 | 0.278 | air | 6 in the patent, asphere |
| 8 | -5.523 | 0.904 | 1.5445 / 55.99 | 7 in the patent, element 4, asphere |
| 9 | -1.064 | 0.312 | air | 8 in the patent, asphere |
| 10 | -1.864 | 0.292 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | 2.054 | 0.357 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.402 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.399 | -2.9805E-02 | 1.688E-02 | -6.9213E-02 | -3.5706E-02 | 6.4931E-02 | 7.3217E-02 | -1.834E-01 |
| 3 | -71.869 | -8.015E-02 | 3.6154E-01 | -9.0927E-01 | 9.6807E-01 | 3.5487E-01 | -2.0579E+00 | 1.351E+00 |
| 4 | -128.75 | -6.9272E-02 | 7.5108E-01 | -2.6852E+00 | 6.4262E+00 | -8.9653E+00 | 6.2401E+00 | -1.5465E+00 |
| 5 | 27.806 | -2.1185E-02 | 5.419E-01 | -2.66E+00 | 9.6992E+00 | -2.089E+01 | 2.4486E+01 | -1.212E+01 |
| 6 | 138.03 | -2.9463E-01 | 4.9876E-01 | -4.5752E+00 | 1.9908E+01 | -4.7479E+01 | 5.8904E+01 | -3.0118E+01 |
| 7 | 113.36 | -2.1449E-01 | 2.8685E-02 | -3.3741E-01 | 1.2419E+00 | -2.161E+00 | 2.0126E+00 | 7.3268E-01 |
| 8 | -45.138 | -8.8937E-02 | 3.6288E-02 | -5.1507E-02 | 2.7321E-02 | 8.1813E-03 | 6.7466E-03 | -7.0116E-03 |
| 9 | -0.97045 | 2.2897E-01 | -2.2548E-01 | 2.2464E-01 | -1.183E-01 | 3.1201E-02 | -3.6272E-03 | 9.5881E-05 |
| 10 | -11.316 | -1.3132E-01 | 8.4316E-02 | -2.5724E-02 | 5.648E-03 | -1.0178E-03 | 1.2474E-04 | -6.8909E-06 |
| 11 | -17.309 | 9.5265E-02 | 5.4348E-02 | -2.6509E-02 | 8.2786E-03 | -1.6308E-03 | 1.7993E-04 | -8.1788E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.592 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.574 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.109 | mm | 0.0489 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -81.067 | mm | 0.649 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.25 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.774 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.4 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element2` (calculated -6.16253): printed −6.109 is about 0.9% off what
  radii, thickness and index 1.6614 give (−6.163).
- **Doubtful value** `f_element3` (calculated -81.7654): same, −81.067 against −81.77.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
