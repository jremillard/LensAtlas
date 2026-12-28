# Miniature camera lens, 5 elements, 2.89 mm, f/2.07

- lens: US9201215B2/embodiment-1
- source: US9201215B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.07
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.89 mm at f/2.07, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.202 | air | stop |
| 2 | 1.069 | 0.506 | 1.544 / 55.9 | element 1, asphere |
| 3 | 220.21 | 0.007 | air | asphere |
| 4 | infinity | 0.028 | air |  |
| 5 | -3.715 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 6 | -200 | 0.306 | air | asphere |
| 7 | -7.794 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 8 | -11.52 | 0.247 | air | asphere |
| 9 | -2.033 | 0.275 | 1.64 / 23.3 | element 4, asphere |
| 10 | -3.344 | 0.043 | air | asphere |
| 11 | 1.219 | 0.627 | 1.544 / 55.9 | element 5, asphere |
| 12 | 1.033 | 0.4 | air | asphere |
| 13 | infinity | 0.175 | 1.517 / 64.2 |  |
| 14 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.014919 | -7.3822E-02 | 3.9046E-01 | -2.1826E+00 | 5E+00 | -6.9235E+00 | 2.175E+00 | 0 |
| 3 | -90 | -2.6352E-02 | -2.4205E+00 | 1.4491E+01 | -4.4177E+01 | 6.5572E+01 | -3.8151E+01 | 0 |
| 5 | -42.708 | 6.8579E-02 | -1.2405E+00 | 1.0734E+01 | -3.572E+01 | 5.7823E+01 | -3.4974E+01 | 0 |
| 6 | -90 | 2.2667E-01 | 4.9252E-01 | -1.102E+00 | 5.2223E+00 | -1.2257E+01 | 1.4323E+01 | 0 |
| 7 | -84.43 | -3.8407E-01 | 3.2548E-01 | -1.0778E+01 | 7.5169E+01 | -2.4757E+02 | 3.9993E+02 | -2.5267E+02 |
| 8 | -90 | 1.3567E-01 | -2.5924E+00 | 5.395E+00 | -1.517E+00 | -1.4478E+01 | 2.6375E+01 | -1.3783E+01 |
| 9 | -87.753 | 1.0394E+00 | -3.0254E+00 | 3.5404E+00 | -1.9564E+00 | -5.6545E-01 | 1.208E+00 | -3.8406E-01 |
| 10 | -18.891 | 8.7494E-01 | -1.9634E+00 | 2.0875E+00 | -1.3821E+00 | 5.7947E-01 | -1.3629E-01 | 1.2733E-02 |
| 11 | -11.798 | -3.9148E-01 | 6.2968E-02 | 1.0965E-01 | 4.0144E-03 | -5.5931E-02 | 2.4185E-02 | -3.1923E-03 |
| 12 | -6.6702 | -2.5366E-01 | 1.9289E-01 | -1.5327E-01 | 8.6394E-02 | -2.9723E-02 | 5.3794E-03 | -3.8056E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.97 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.68 | mm | 0.309 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.82 | mm | 0.0706 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 67.4 | mm | 0.539 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 66.3027): weak element, printed radii and thickness
  too coarse to reproduce it (table gives 66.30).
