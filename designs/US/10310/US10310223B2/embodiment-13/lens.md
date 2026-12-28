# Miniature camera lens, 6 elements, 9 mm, f/2.05

- lens: US10310223B2/embodiment-13
- source: US10310223B2
- example: Embodiment 13, TABLE-US-00048 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.05
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 9 mm at f/2.05, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.72 | air | stop |
| 2 | 3.691 | 1.573 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.182 | 0.154 | air | asphere |
| 4 | -3.603 | 0.448 | 1.639 / 23.3 | element 2, asphere |
| 5 | -200 | 0.124 | air | asphere |
| 6 | 1.524 | 0.463 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.453 | 2.436 | air | asphere |
| 8 | -1.539 | 0.5 | 1.639 / 23.3 | element 4, asphere |
| 9 | -2.069 | 0.1 | air | asphere |
| 10 | 9.785 | 0.539 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.121 | 0.511 | air | asphere |
| 12 | -4.129 | 1.312 | 1.515 / 56.5 | element 6, asphere |
| 13 | -15.04 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.42435 | 9.2705E-04 | 1.1417E-04 | 0 | 0 | 0 | 0 |
| 3 | 3.2757 | 1.326E-02 | 1.3973E-04 | -9.1755E-04 | 2.2876E-04 | -1.8101E-05 | 0 |
| 4 | -31.771 | 2.3493E-02 | -3.1715E-03 | -8.4211E-04 | 3.3346E-04 | -3.1345E-05 | 0 |
| 5 | 90 | 4.0523E-02 | -6.2854E-03 | -6.4231E-04 | 4.2855E-04 | -4.528E-05 | 0 |
| 6 | -4.0292 | 3.4304E-02 | -7.467E-03 | 1.3032E-03 | -4.4667E-04 | 5.2218E-05 | 0 |
| 7 | -1.3035 | -3.5477E-02 | 1.9672E-02 | -6.5866E-03 | 6.3761E-04 | 0 | 0 |
| 8 | -3.1567 | -1.6207E-02 | 5.2855E-03 | 2.6418E-04 | -4.8253E-04 | 7.6712E-05 | 0 |
| 9 | -5.1842 | -5.1491E-02 | 2.2041E-02 | -5.6255E-03 | 1.0997E-03 | -1.7626E-04 | 1.8973E-05 |
| 10 | 18.517 | -3.6283E-02 | 6.6139E-03 | -2.1053E-03 | -4.2499E-05 | 2.9891E-05 | 0 |
| 11 | 0.50059 | 5.0576E-02 | -8.7498E-03 | -6.014E-04 | 1.8082E-04 | -6.0305E-06 | 0 |
| 12 | 0.072976 | 6.7262E-02 | -1.6392E-02 | 2.988E-03 | -4.0908E-04 | 3.387E-05 | -1.159E-06 |
| 13 | 22.455 | 6.0114E-03 | -3.872E-03 | 8.2499E-04 | -9.2664E-05 | 4.196E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00048 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00048 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.75 | mm | 0.046 | printed | TABLE-US-00048 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 29.79 | mm | 0.238 | printed | TABLE-US-00048 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.9 | mm | 0.119 | printed | TABLE-US-00048 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.41 | mm | 0.0433 | printed | TABLE-US-00048 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.53 | mm | 0.0922 | printed | TABLE-US-00048 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
