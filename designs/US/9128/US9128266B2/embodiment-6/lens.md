# Miniature camera lens, 5 elements, 2.87 mm, f/2.63

- lens: US9128266B2/embodiment-6
- source: US9128266B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.63
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.87 mm at f/2.63, with a half field of 38 degrees.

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
| 1 | infinity | -0.092 | air | stop |
| 2 | 1.201 | 0.2 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.025 | 0.086 | air | asphere |
| 4 | 1.699 | 0.483 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.524 | 0.03 | air | asphere |
| 6 | -20.487 | 0.322 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.276 | 0.449 | air | asphere |
| 8 | -1.081 | 0.469 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.307 | 0.03 | air | asphere |
| 10 | 1.354 | 0.759 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.145 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.083 | 2.4356E-02 | -1.9231E-01 | -1.1101E+00 | 1.8998E+00 | -2.0658E+00 | 0 | 0 |
| 3 | -3.1534 | 1.0301E-02 | -2.1414E-01 | -1.0913E+00 | 6.4606E-01 | -5.8373E-01 | 0 | 0 |
| 4 | -9.9473 | 1.4152E-01 | -2.0542E-02 | -8.4305E-01 | 9.8372E-01 | 4.8181E-01 | -8.9488E-01 | 0 |
| 5 | -5.8764 | -1.021E-01 | -1.7556E+00 | 1.4002E+01 | -5.4451E+01 | 1.1212E+02 | -1.1296E+02 | 4.3603E+01 |
| 6 | 1 | -1.8494E-01 | 9.322E-02 | 2.2743E-01 | -1.4717E+00 | 2.098E+00 | -1.5004E+00 | 1.9616E-11 |
| 7 | -7.0093 | -1.1706E-01 | 1.4856E-01 | -5.1237E-01 | 9.8099E-01 | -7.8351E-01 | 1.9554E-01 | 2.4874E-10 |
| 8 | -11.625 | -2.9105E-01 | -9.441E-01 | 5.9032E+00 | -1.7268E+01 | 2.9474E+01 | -2.497E+01 | 8.0482E+00 |
| 9 | -1.2147 | -1.2575E-01 | -8.2834E-01 | 3.6159E+00 | -7.2782E+00 | 8.5682E+00 | -5.0974E+00 | 1.1659E+00 |
| 10 | -10.184 | -3.0937E-01 | 8.0404E-02 | 1.9724E-01 | -2.4653E-01 | 1.345E-01 | -3.8603E-02 | 4.5253E-03 |
| 11 | -5.359 | -9.2889E-02 | -3.2109E-02 | 6.4139E-02 | -4.0264E-02 | 1.2846E-02 | -2.0893E-03 | 1.3046E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.42 | mm | 0.171 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.18 | mm | 0.0254 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -42.81 | mm | 0.342 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 52.44 | mm | 0.42 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
