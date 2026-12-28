# Miniature camera lens, 6 elements, 6.64 mm, f/2.65

- lens: US9488808B1/embodiment-6
- source: US9488808B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.64
- f_number: 2.65
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.64 mm at f/2.65, with a half field of 19.3 degrees.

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
- Half field: 19.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.565 | air | stop |
| 2 | 1.645 | 0.959 | 1.544 / 55.9 | element 1, asphere |
| 3 | -16.378 | 0.05 | air | asphere |
| 4 | -327.261 | 0.312 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.367 | 0.342 | air | asphere |
| 6 | -20.548 | 0.688 | 1.64 / 23.3 | element 3, asphere |
| 7 | -11.786 | 0.192 | air | asphere |
| 8 | -4.629 | 0.369 | 1.535 / 55.7 | element 4, asphere |
| 9 | 18.302 | 0.305 | air | asphere |
| 10 | 14.846 | 0.889 | 1.583 / 30.2 | element 5, asphere |
| 11 | 11.74 | 0.905 | air | asphere |
| 12 | -5.89 | 0.655 | 1.535 / 55.7 | element 6, asphere |
| 13 | -9.012 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.0856 | 1.6354E-01 | -9.5112E-02 | 6.481E-02 | -2.6287E-02 | 5.4449E-03 | -2.1812E-04 | 0 |
| 3 | -63.201 | -1.0258E-01 | 3.537E-01 | -5.1555E-01 | 3.9813E-01 | -1.5873E-01 | 2.5505E-02 | 0 |
| 4 | 90 | -1.5336E-01 | 5.3225E-01 | -7.5979E-01 | 6.1084E-01 | -2.6359E-01 | 4.5761E-02 | 0 |
| 5 | 8.3036 | -1.282E-01 | 3.4697E-01 | -3.6554E-01 | 2.3945E-01 | 9.9876E-02 | -1.3693E-01 | 0 |
| 6 | -0.35874 | -1.3432E-01 | 1.9922E-01 | -2.5834E-02 | 2.0638E-02 | 2.2134E-03 | -2.0233E-02 | 0 |
| 7 | 72.581 | -2.1663E-01 | 3.3638E-01 | -1.4447E-01 | -6.8415E-02 | 2.328E-01 | -1.3067E-01 | 0 |
| 8 | 16.923 | -2.904E-01 | 5.901E-01 | -6.0034E-01 | 3.0872E-01 | 5.3265E-02 | -7.3259E-02 | 0 |
| 9 | 90 | -2.1927E-01 | 4.0595E-01 | -5.4914E-01 | 4.0317E-01 | -1.523E-01 | 2.5999E-02 | 0 |
| 10 | 90 | -2.1458E-01 | 1.3552E-01 | -1.0528E-01 | 2.9096E-02 | -8.9E-04 | 4.6334E-04 | 0 |
| 11 | -1.5797 | -1.0822E-01 | 7.3259E-02 | -5.5572E-02 | 3.4915E-02 | -1.4939E-02 | 3.5209E-03 | -3.6027E-04 |
| 12 | 3.8645 | -1.1101E-01 | 1.0273E-01 | -6.0834E-02 | 1.9007E-02 | -3.0031E-03 | 1.8567E-04 | -3.1018E-06 |
| 13 | -21.027 | -1.2081E-01 | 8.8386E-02 | -4.0606E-02 | 9.7617E-03 | -1.1948E-03 | 4.9003E-05 | 2.9172E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.64 | mm | 0.0266 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.92 | mm | 0.335 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.87 | mm | 0.055 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -107.51 | mm | 0.86 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -34.28 | mm | 0.274 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
