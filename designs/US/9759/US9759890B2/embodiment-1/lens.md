# Miniature camera lens, 5 elements, 3.421 mm, f/2.05

- lens: US9759890B2/embodiment-1
- source: US9759890B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.421
- f_number: 2.05
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.421 mm at f/2.05, with a half field of
41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop in the patent, stop |
| 2 | 1.42086 | 0.552 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 114.06203 | 0.066 | air | 2 in the patent, asphere |
| 4 | -5.28186 | 0.225 | 1.651 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 15.69255 | 0.255 | air | 4 in the patent, asphere |
| 6 | 11.40793 | 0.235 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 11.54192 | 0.417 | air | 6 in the patent, asphere |
| 8 | -4.80314 | 0.657 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -1.11946 | 0.467 | air | 8 in the patent, asphere |
| 10 | -2.58104 | 0.272 | 1.5441 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.95912 | 0.4 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.341 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.068146 | -1.1921E-02 | 2.0851E-02 | -8.5269E-02 | 2.1275E-02 | 3.49E-02 | 2.2141E-02 | -1.2501E-01 |
| 3 | 0 | -2.281E-02 | -1.3024E-02 | 8.8008E-02 | -1.3505E-01 | -1.2073E-01 | 6.2492E-03 | 8.2286E-02 |
| 4 | 0 | 6.8314E-02 | 5.6668E-02 | 7.9184E-03 | -4.0275E-02 | -8.4171E-02 | -7.0973E-02 | 1.4224E-01 |
| 5 | -387.93 | 7.2878E-02 | 2.2776E-02 | -3.4173E-02 | 7.7336E-02 | -8.7613E-02 | -4.8772E-02 | 7.1592E-02 |
| 6 | -253.53 | -2.4977E-01 | -3.5405E-02 | -1.0712E-01 | 1.9118E-02 | 2.5398E-01 | 2.4167E-01 | -2.6535E-01 |
| 7 | 116.37 | -1.9958E-01 | -4.839E-02 | 1.5556E-02 | 4.3468E-02 | 3.8021E-02 | 3.975E-02 | 3.2725E-02 |
| 8 | 7.7631 | -7.1962E-04 | -1.4944E-02 | -3.2077E-02 | 6.2996E-03 | 4.3361E-03 | 1.002E-03 | -6.6594E-04 |
| 9 | -3.8572 | -7.6404E-02 | 8.078E-02 | -3.643E-02 | 7.5631E-03 | -3.3522E-04 | 4.0454E-04 | -2.3129E-04 |
| 10 | -3.0986 | -4.521E-02 | 1.2481E-02 | 7.2775E-04 | -2.3569E-04 | -8.7006E-06 | -6.1753E-08 | 1.3877E-06 |
| 11 | -16.962 | -5.9473E-02 | 1.8896E-02 | -4.2178E-03 | 5.1014E-04 | -3.202E-05 | -4.9603E-07 | 2.9298E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.421 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.045 | mm | 0.0484 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 892.407 | mm | 7.14 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.524 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.005 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.5 deg | 3.088 | mm | 0.0618 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 2.6449). The patent means something else, or the number was misread.
