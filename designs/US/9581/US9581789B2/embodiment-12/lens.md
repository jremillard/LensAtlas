# Miniature camera lens, 5 elements, 5.75 mm, f/3.2

- lens: US9581789B2/embodiment-12
- source: US9581789B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: 3.2
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.75 mm at f/3.2, with a half field of 19.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.373 | 0.758 | 1.535 / 55.7 | element 1, asphere |
| 2 | 35.573 | 0.031 | air | asphere |
| 3 | infinity | 0.019 | air | stop |
| 4 | 51.756 | 0.371 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.861 | 0.277 | air | asphere |
| 6 | 113.987 | 0.545 | 1.639 / 23.5 | element 3, asphere |
| 7 | 60.249 | 0.059 | air | asphere |
| 8 | -207.683 | 0.355 | 1.514 / 56.8 | element 4, asphere |
| 9 | 18.321 | 1.279 | air | asphere |
| 10 | -2.75 | 0.447 | 1.535 / 55.7 | element 5, asphere |
| 11 | -23.903 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.7629 | 2.5797E-01 | -2.4842E-01 | 2.4506E-01 | -1.9676E-01 | 9.0998E-02 | -2.7615E-02 |
| 2 | -25.124 | -1.0445E-01 | 1.2139E-01 | -3.7721E-02 | -5.6591E-02 | -1.4955E-02 | 3.0143E-02 |
| 4 | 74.069 | -1.8005E-02 | 1.5921E-01 | 6.0584E-01 | -2.5947E+00 | 3.8029E+00 | -2.0394E+00 |
| 5 | -0.38162 | 1.3437E-01 | 9.1286E-02 | 1.3196E+00 | -5.0209E+00 | 9.3786E+00 | -6.3249E+00 |
| 6 | 42.135 | -1.4116E-01 | 3.1641E-01 | -3.2858E-01 | 7.7844E-01 | -5.2987E-01 | 0 |
| 7 | -0.85557 | -3.7216E-01 | 1.4544E+00 | -3.6284E+00 | 4.8627E+00 | -2.4732E+00 | 0 |
| 8 | -35.909 | -1.5753E-01 | 1.1407E+00 | -2.7407E+00 | 1.7384E+00 | 1.6774E+00 | -1.8366E+00 |
| 9 | 89.505 | 1.5497E-01 | 1.8664E-01 | -9.4356E-01 | 1.1951E+00 | -6.7148E-01 | 1.4429E-01 |
| 10 | -33.999 | -2.152E-01 | 1.636E-01 | -5.4648E-02 | 1.2459E-03 | -1.8169E-03 | 1.1843E-03 |
| 11 | -0.88137 | -9.7645E-02 | 2.4152E-02 | 1.1993E-02 | -9.9641E-03 | 1.8807E-03 | -9.6556E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -200.79 | mm | 1.61 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.76 | mm | 0.262 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
