# Miniature camera lens, 5 elements, 4.43 mm, f/1.96

- lens: US9638894B2/embodiment-1
- source: US9638894B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.43
- f_number: 1.96
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.43 mm at f/1.96, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.399 | air | stop |
| 2 | 1.739 | 0.95 | 1.53 / 55.8 | element 1, asphere |
| 3 | -107.689 | 0.035 | air | asphere |
| 4 | 17.797 | 0.25 | 1.65 / 21.5 | element 2, asphere |
| 5 | 3.126 | 0.366 | air | asphere |
| 6 | 20.441 | 0.56 | 1.583 / 30.2 | element 3, asphere |
| 7 | -16.061 | 0.563 | air | asphere |
| 8 | 61.904 | 0.563 | 1.639 / 23.5 | element 4, asphere |
| 9 | 7.511 | 0.096 | air | asphere |
| 10 | 2.015 | 0.9 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.608 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0037512 | 3.6848E-03 | -3.1035E-02 | 7.9029E-02 | -1.0293E-01 | 6.5236E-02 | -1.737E-02 | 0 |
| 3 | -1 | -9.0294E-02 | 4.2594E-01 | -8.7253E-01 | 8.8804E-01 | -4.7007E-01 | 1.0003E-01 | 0 |
| 4 | -90 | -1.1135E-01 | 4.8198E-01 | -9.3827E-01 | 9.6282E-01 | -5.1746E-01 | 1.141E-01 | 0 |
| 5 | -41.417 | 1.0975E-01 | -3.5245E-02 | -4.9575E-02 | 1.4756E-01 | -1.2966E-01 | 4.7283E-02 | 0 |
| 6 | -3.5955 | -7.7263E-02 | 5.1723E-02 | -1.5589E-01 | 2.2873E-01 | -1.813E-01 | 5.8617E-02 | 0 |
| 7 | -90 | -3.319E-02 | -9.6424E-02 | 1.3791E-01 | -1.2873E-01 | 7.474E-02 | -2.5523E-02 | 4.5425E-03 |
| 8 | -68.947 | 9.5343E-02 | -1.4742E-01 | 7.3455E-02 | -2.188E-02 | -5.1405E-05 | 9.0656E-04 | 0 |
| 9 | -30.724 | 1.0301E-02 | -2.3333E-02 | 6.3412E-03 | -1.7112E-03 | 3.8458E-04 | -3.3367E-05 | 0 |
| 10 | -2.6187 | -2.3447E-01 | 1.0724E-01 | -3.0603E-02 | 5.9532E-03 | -7.3274E-04 | 5.0479E-05 | -1.4733E-06 |
| 11 | -1.1221 | -1.8091E-01 | 7.6484E-02 | -2.5451E-02 | 5.6232E-03 | -7.5041E-04 | 5.4047E-05 | -1.5953E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.5 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.43 | mm | 0.107 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -64.19 | mm | 0.514 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
