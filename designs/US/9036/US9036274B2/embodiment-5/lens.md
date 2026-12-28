# Miniature camera lens, 5 elements, 2.27 mm, f/2.2

- lens: US9036274B2/embodiment-5
- source: US9036274B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 2.2
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.27 mm at f/2.2, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 1.128 | 0.31 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.135 | 0.173 | air | asphere |
| 4 | 1.627 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 0.849 | 0.056 | air | asphere |
| 6 | 2.192 | 0.545 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.953 | 0.204 | air | asphere |
| 8 | -0.448 | 0.269 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.659 | 0.038 | air | asphere |
| 10 | 0.838 | 0.378 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.657 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18519 | -5.0087E-04 | 6.0828E-01 | -1.7697E+00 | 3.4368E+00 | -9.1654E-01 | -5.0795E-01 | 0 |
| 3 | -25.382 | -7.9953E-02 | 2.467E-01 | 7.6747E-01 | -6.051E+00 | 6.4154E+00 | -2.0671E-01 | 0 |
| 4 | -27.256 | -9.3106E-01 | -3.3339E-01 | 1.6954E+00 | -5.2558E+00 | -6.0982E+00 | 2.8639E-02 | 0 |
| 5 | -5.2383 | -7.3957E-01 | 4.3517E-01 | -2.982E-01 | -1.2683E+00 | -2.474E+00 | 5.5951E+00 | 0 |
| 6 | -11.801 | -1.8012E-01 | -4.4315E-01 | 6.1118E-02 | 1.3638E+00 | 1.2264E+00 | -1.7114E+00 | -1.666E+00 |
| 7 | -0.035884 | -2.2399E-01 | 4.0456E-01 | -7.9709E-01 | 1.0187E+00 | 4.063E+00 | -1.7059E+00 | 0 |
| 8 | -2.6015 | -4.3943E-01 | -5.5463E-01 | 1.8471E+00 | -9.0437E-01 | 1.7734E+00 | 2.5663E+00 | -4.5309E+00 |
| 9 | -0.83984 | 6.0659E-01 | -8.1358E-01 | 3.1289E-01 | 6.797E-01 | 1.336E-01 | -2.0977E-01 | 1.5293E-01 |
| 10 | -6.7867 | -5.1464E-01 | 9.8498E-02 | -1.2423E-01 | 1.799E-02 | 1.1649E-01 | 1.7476E-01 | -1.417E-01 |
| 11 | -4.3335 | -3.2566E-01 | 1.5042E-01 | -5.888E-02 | 8.0608E-03 | 2.9196E-03 | -2.921E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.66 | mm | 0.0373 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.55 | mm | 0.164 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -20.7517): printed -20.55, calc -20.75; within
  sensitivity to the 3-decimal radii.
