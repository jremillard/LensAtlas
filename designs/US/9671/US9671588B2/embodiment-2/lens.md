# Miniature camera lens, 6 elements, 3.85 mm, f/2.03

- lens: US9671588B2/embodiment-2
- source: US9671588B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.03
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.85 mm at f/2.03, with a half field of 38 degrees.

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
| 1 | infinity | -0.205 | air | stop |
| 2 | 1.865 | 0.3 | 1.639 / 23.5 | element 1, asphere |
| 3 | 1.492 | 0.125 | air | asphere |
| 4 | 1.946 | 0.746 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.338 | 0.082 | air | asphere |
| 6 | -43.214 | 0.257 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.089 | 0.286 | air | asphere |
| 8 | 4.419 | 0.294 | 1.639 / 23.5 | element 4, asphere |
| 9 | 5.115 | 0.576 | air | asphere |
| 10 | 23.394 | 0.631 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.323 | 0.05 | air | asphere |
| 12 | 2.113 | 0.437 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.744 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.95006 | -4.8463E-02 | 1.7148E-02 | -5.39E-03 | -3.0618E-03 | 0 | 0 |
| 3 | -1.4696 | -7.9417E-02 | 3.7001E-02 | -1.5693E-02 | 0 | 0 | 0 |
| 4 | -5.1972 | 2.6637E-02 | -3.8254E-02 | 9.7414E-03 | -3.9222E-03 | 0 | 0 |
| 5 | -90 | -1.8368E-02 | -1.7579E-01 | 1.6829E-01 | -5.1187E-02 | 0 | 0 |
| 6 | 18.649 | 1.1132E-01 | -4.3697E-01 | 4.4501E-01 | -1.8095E-01 | 2.5264E-02 | 0 |
| 7 | 2.826 | -1.1792E-02 | -1.2813E-01 | 1.211E-01 | -4.9657E-02 | 6.5309E-03 | 0 |
| 8 | -59.209 | -8.4909E-02 | 5.6241E-02 | -9.669E-02 | 7.3382E-02 | -1.7548E-02 | 0 |
| 9 | -18.336 | -1.5264E-01 | 8.3547E-02 | -6.455E-02 | 1.3063E-02 | 1.6176E-02 | -5.6694E-03 |
| 10 | -3.347 | 9.416E-02 | -1.2263E-01 | 9.9072E-02 | -5.3443E-02 | 1.5774E-02 | -2.0349E-03 |
| 11 | -8.3516 | 4.6088E-02 | -8.1544E-02 | 7.2034E-02 | -2.5383E-02 | 3.5764E-03 | -1.54E-04 |
| 12 | -0.26657 | -2.4725E-01 | 5.4175E-03 | 5.1453E-02 | -2.0237E-02 | 3.0896E-03 | -1.7312E-04 |
| 13 | -3.7283 | -1.2284E-01 | 4.7993E-02 | -1.2048E-02 | 1.854E-03 | -1.633E-04 | 6.2775E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.61 | mm | 0.349 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.42 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
