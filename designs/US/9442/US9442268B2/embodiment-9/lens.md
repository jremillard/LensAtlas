# Miniature camera lens, 3 elements, 1.83 mm, f/2.45

- lens: US9442268B2/embodiment-9
- source: US9442268B2
- example: Embodiment 9, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.45
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Annular optical element and
optical photographing lens assembly". It has 3 elements and 6 aspheric surfaces. The focal length is
1.83 mm at f/2.45, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 0.727 | 0.36 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.739 | 0.192 | air | asphere |
| 4 | -0.716 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -1.002 | 0.31 | air | asphere |
| 6 | 0.833 | 0.315 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.682 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.41142 | -4.0899E-01 | 5.4582E+00 | -9.752E+01 | 6.5617E+02 | -1.8384E+03 | 0 | 0 |
| 3 | 52.284 | -8.1136E-01 | -1.8293E+00 | 7.4055E+00 | -1.76E+02 | 2.7093E+02 | 0 | 0 |
| 4 | 0.62356 | -5.1432E-01 | -2.7257E+00 | 1.054E+02 | -4.0829E+02 | -2.7289E+01 | 0 | 0 |
| 5 | 2.638 | -6.7133E-01 | 9.5694E+00 | -8.8113E+00 | 1.1917E+02 | -3.4371E+02 | 4.0588E+02 | 0 |
| 6 | -2.7816 | -2.1942E+00 | 4.7232E+00 | -7.0657E+00 | 6.638E+00 | -2.555E+00 | 0 | 0 |
| 7 | -4.0543 | -1.1362E+00 | 1.9954E+00 | -2.6424E+00 | 1.5444E+00 | 5.6994E-01 | -1.4095E+00 | 6.1092E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00031 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00031 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00031 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.53 | mm | 0.204 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 3, 5 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element3` (calculated -26.0977): very weak element (printed -25.53, calc
  -26.10); rounded table values.
