# Miniature camera lens, 5 elements, 1.57 mm, f/2.06

- lens: US8908288B2/embodiment-4
- source: US8908288B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.06
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 1.57 mm at f/2.06, with a
half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.661 | 0.284 | 1.634 / 23.8 | element 1, asphere |
| 2 | 1.589 | 0.179 | air | asphere |
| 3 | infinity | -0.034 | air | stop |
| 4 | 1.952 | 0.364 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.824 | 0.098 | air | asphere |
| 6 | -3.918 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.642 | 0.069 | air | asphere |
| 8 | -2.533 | 0.549 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.517 | 0.03 | air | asphere |
| 10 | 0.816 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.429 | 0.325 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.35607 | 3.4174E-01 | 5.4835E-01 | -3.2235E+00 | 1.0783E+01 | -1.4646E+01 | 0 | 0 |
| 2 | -0.62394 | 1.2006E+00 | -2.5302E+00 | 2.8561E+01 | -9.8576E+01 | 1.1732E+02 | 0 | 0 |
| 4 | 4.449 | 3.3699E-01 | -1.1759E+00 | 5.6016E+00 | -4.5449E+01 | 0 | 0 | 0 |
| 5 | -12.457 | -1.5347E+00 | 1.2582E+00 | -1.521E+01 | 4.6404E+01 | 0 | 0 | 0 |
| 6 | -23.986 | -2.9861E+00 | 4.436E+00 | -4.1258E+01 | 2.0111E+02 | -1.9307E+02 | 0 | 0 |
| 7 | -24.906 | -8.9876E-01 | 1.7342E+00 | -3.5633E+00 | 0 | 0 | 0 | 0 |
| 8 | 13.867 | 9.6474E-01 | -3.45E+00 | 1.4587E+01 | -5.129E+01 | 1.1445E+02 | -1.4164E+02 | 7.5251E+01 |
| 9 | -1.767 | -3.3465E-01 | -3.0967E-01 | 2.2003E+00 | -4.3985E+00 | 5.1679E+00 | 1.6858E+01 | -2.5701E+01 |
| 10 | -2.3538 | -1.4309E+00 | 2.518E+00 | -3.7173E+00 | 3.6844E+00 | -2.2191E+00 | 8.46E-01 | -1.7262E-01 |
| 11 | -3.1282 | -8.4952E-01 | 1.5085E+00 | -2.1054E+00 | 1.8795E+00 | -1.0183E+00 | 3.0282E-01 | -3.7671E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 110.46 | mm | 0.884 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 108.997): very weak element; rounding of radii and
  index gives 109 against printed 110.46.
