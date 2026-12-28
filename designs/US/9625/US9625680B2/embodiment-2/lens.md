# Miniature camera lens, 5 elements, 2.88 mm, f/2.4

- lens: US9625680B2/embodiment-2
- source: US9625680B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.4
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.88 mm at f/2.4, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop |
| 2 | 1.201 | 0.2 | 1.639 / 23.5 | element 1, asphere |
| 3 | 1.145 | 0.096 | air | asphere |
| 4 | 2.261 | 0.521 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.481 | 0.03 | air | asphere |
| 6 | 128.439 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.481 | 0.449 | air | asphere |
| 8 | -1.081 | 0.46 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.78 | 0.03 | air | asphere |
| 10 | 1.157 | 0.759 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.256 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2865 | 2.4356E-02 | 4.0539E-02 | -1.4487E+00 | 1.8998E+00 | -2.0658E+00 | 0 | 0 |
| 3 | -3.1534 | 1.0301E-02 | 7.6565E-02 | -1.0913E+00 | 5.7536E-01 | -5.8373E-01 | 0 | 0 |
| 4 | -28.725 | 1.5368E-01 | -1.3089E-01 | 7.1136E-02 | 2.4317E-01 | 4.8181E-01 | -8.9488E-01 | 0 |
| 5 | -4.955 | -2.8482E-01 | 5.86E-01 | -4.4498E+00 | 2.5503E+01 | -7.6148E+01 | 1.1238E+02 | -6.2644E+01 |
| 6 | -90 | -1.8494E-01 | 9.9357E-03 | 2.068E-01 | -1.1418E+00 | 2.098E+00 | -1.5004E+00 | 0 |
| 7 | -7.0093 | -5.4062E-02 | -2.2308E-02 | -5.1237E-01 | 8.7748E-01 | -6.3588E-01 | 1.9554E-01 | 0 |
| 8 | -12.092 | -3.9329E-01 | 2.4059E+00 | -1.2621E+01 | 3.998E+01 | -7.3131E+01 | 6.8489E+01 | -2.5231E+01 |
| 9 | -1.1679 | -1.2398E-01 | 5.9533E-01 | -2.5276E+00 | 6.145E+00 | -7.8188E+00 | 4.8879E+00 | -1.1801E+00 |
| 10 | -10.184 | -3.6802E-02 | -3.6827E-01 | 4.0428E-01 | 2.2169E-02 | -3.0902E-01 | 1.9448E-01 | -3.9254E-02 |
| 11 | -1.102 | -2.5288E-01 | 7.1803E-02 | 6.6063E-03 | -1.267E-02 | 3.3658E-03 | -2.7585E-04 | -7.8003E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 96.1 | mm | 0.769 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.29 | mm | 0.0583 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 97.9335): very weak element (printed 96.10, calc
  97.93); explained by rounding of the printed radii/index.
