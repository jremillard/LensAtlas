# Miniature camera lens, 4 elements, 2.36 mm, f/1.8

- lens: US10634873B2/embodiment-10
- source: US10634873B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 1.8
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 2.36 mm at f/1.8, with a half field of 43.4
degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.35 | 0.542 | 1.584 / 28.2 | element 1, asphere |
| 3 | 3.785 | 0.328 | air | asphere |
| 4 | -16.605 | 0.278 | 1.656 / 21.3 | element 2, asphere |
| 5 | -5.7 | 0.249 | air | asphere |
| 6 | -1.013 | 0.38 | 1.582 / 30.2 | element 3, asphere |
| 7 | -0.738 | 0.182 | air | asphere |
| 8 | 1.467 | 0.418 | 1.688 / 18.7 | element 4, asphere |
| 9 | 0.769 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5044 | -1.3187E-01 | 2.1246E+00 | -1.2215E+01 | 3.6256E+01 | -5.4434E+01 | 3.2161E+01 | 0 |
| 3 | 10.265 | 3.4223E-02 | -2.0348E+00 | 1.0763E+01 | -3.4036E+01 | 5.0385E+01 | -2.5618E+01 | -4.8799E+00 |
| 4 | -90 | -5.6092E-01 | 2.1196E+00 | -1.7129E+01 | 6.8427E+01 | -1.8863E+02 | 2.9953E+02 | -1.8799E+02 |
| 5 | -32.215 | -1.7913E-01 | -9.4201E-01 | 6.7388E+00 | -2.7628E+01 | 5.4795E+01 | -4.9509E+01 | 1.7088E+01 |
| 6 | 0.095516 | 6.6544E-01 | -3.3468E+00 | 1.2778E+01 | -2.971E+01 | 4.5635E+01 | -3.9054E+01 | 1.373E+01 |
| 7 | -5.5201 | -1.2236E+00 | 4.0302E+00 | -1.1278E+01 | 1.9944E+01 | -1.8696E+01 | 8.552E+00 | -1.5038E+00 |
| 8 | -0.67958 | -6.3155E-01 | 5.2657E-01 | -2.9289E-01 | 1.0103E-01 | -1.9624E-02 | 1.8249E-03 | -5.0883E-05 |
| 9 | -4.3677 | -2.9848E-01 | 2.8322E-01 | -1.8577E-01 | 7.8158E-02 | -1.9985E-02 | 2.7788E-03 | -1.5954E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.1 | mm | 0.105 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
