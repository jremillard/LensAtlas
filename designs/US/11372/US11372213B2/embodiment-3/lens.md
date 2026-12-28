# Miniature camera lens, 5 elements, 3.165 mm, f/2.2

- lens: US11372213B2/embodiment-3
- source: US11372213B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.165
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.165 mm at f/2.2, with a half field of 38 degrees.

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
- Half field: 37.9995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop in the patent, stop |
| 2 | 1.399 | 0.437 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 4.834 | 0.036 | air | 2 in the patent, asphere |
| 4 | 3.445 | 0.259 | 1.651 / 21.49 | 3 in the patent, element 2, asphere |
| 5 | 2.174 | 0.337 | air | 4 in the patent, asphere |
| 6 | 4.856 | 0.315 | 1.651 / 21.49 | 5 in the patent, element 3, asphere |
| 7 | 2.383 | 0.082 | air | 6 in the patent, asphere |
| 8 | -31.768 | 0.817 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -0.861 | 0.222 | air | 8 in the patent, asphere |
| 10 | 11.13 | 0.409 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 0.928 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.546 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.507727 | 5.45652E-03 | 3.5263E-02 | -7.76817E-01 | 2.85039E+00 | -4.28926E+00 | 1.51626E+00 | 1.03872E+00 |
| 3 | -11.0982 | -5.97226E-01 | 1.46759E+00 | 1.27433E+00 | -1.31282E+01 | 2.11091E+01 | -8.23814E+00 | -2.99547E+00 |
| 4 | 0.796103 | -6.85438E-01 | 1.48726E+00 | 2.31745E+00 | -1.6428E+01 | 2.65419E+01 | -1.29794E+01 | -1.19361E+00 |
| 5 | 4.21121 | -2.55798E-01 | 3.3495E-02 | 4.13955E+00 | -1.43172E+01 | 2.10998E+01 | -1.19803E+01 | 4.78527E-01 |
| 6 | 16.5981 | -4.93767E-01 | 4.47944E-01 | -1.66343E+00 | 8.48659E+00 | -2.0549E+01 | 2.36613E+01 | -1.03024E+01 |
| 7 | 4.24802 | -3.67904E-01 | -1.60569E-01 | 8.72859E-01 | -1.14579E+00 | 3.93245E-01 | 3.87343E-01 | -3.28617E-01 |
| 8 | 90.0001 | 1.21325E-01 | -5.49881E-01 | 1.09217E+00 | -1.13678E+00 | 6.39542E-01 | -1.41302E-01 | -2.32744E-02 |
| 9 | -4.46799 | -3.26658E-01 | 5.20654E-01 | -7.87532E-01 | 9.60386E-01 | -7.18859E-01 | 3.12108E-01 | -5.84987E-02 |
| 10 | 12.536 | -3.27621E-01 | 6.25726E-02 | 1.89001E-01 | -2.23153E-01 | 1.01922E-01 | -1.7009E-02 | 2.62361E-04 |
| 11 | -5.59661 | -2.29786E-01 | 1.74788E-01 | -9.31506E-02 | 3.12323E-02 | -6.3765E-03 | 7.17741E-04 | -3.4062E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.165 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.465 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.846 | mm | 0.0788 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.569 | mm | 0.0606 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.613 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.919 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9995 deg | 2.492 | mm | 0.0498 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
