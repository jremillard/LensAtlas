# Miniature camera lens, 5 elements, 1.95 mm, f/2

- lens: US9223114B2/embodiment-4
- source: US9223114B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 1.95 mm at f/2, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 1.156 | 0.18 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.116 | 0.079 | air | asphere |
| 4 | 1.774 | 0.378 | 1.544 / 55.9 | element 2, asphere |
| 5 | -92.674 | 0.055 | air | asphere |
| 6 | 1.918 | 0.189 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.311 | 0.287 | air | asphere |
| 8 | -0.955 | 0.511 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.528 | 0.03 | air | asphere |
| 10 | 1.387 | 0.376 | 1.64 / 23.3 | element 5, asphere |
| 11 | 0.574 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.3385 | -1.4504E-01 | 3.5661E+00 | -4.1444E+01 | 2.2395E+02 | -6.1485E+02 | 6.6034E+02 | 0 |
| 3 | -2.0727 | -2.5907E-01 | 8.8575E-01 | -1.4312E+01 | 6.1302E+01 | -1.5018E+02 | 1.8188E+02 | 0 |
| 4 | -11.106 | 4.1189E-02 | -1.3765E+00 | 7.937E+00 | -6.2142E+01 | 2.2127E+02 | -2.3498E+02 | 0 |
| 5 | -1 | -1.2858E+00 | -3.6091E+00 | 7.1696E+01 | -4.8411E+02 | 1.7637E+03 | -3.1652E+03 | 2.2047E+03 |
| 6 | -21.186 | -1.2675E+00 | 1.4213E+00 | -9.0384E+00 | 5.0259E+01 | -7.2004E+01 | 2.8704E+00 | 1.7348E+01 |
| 7 | -6.4658 | -2.4364E-01 | -7.4223E-01 | 4.8157E+00 | -1.1846E+01 | 2.1046E+01 | -2.3087E+01 | 9.0714E+00 |
| 8 | -1.4273 | 9.3217E-02 | -1.0174E+00 | 6.7144E+00 | -1.1106E+01 | 6.5926E+00 | 1.9267E+00 | -3.6365E+00 |
| 9 | -1.6985 | 3.5563E-01 | -2.6745E+00 | 7.8254E+00 | -1.4362E+01 | 1.9872E+01 | -1.5376E+01 | 4.5947E+00 |
| 10 | -1.5461 | -4.2071E-01 | 4.103E-01 | -2.7531E-01 | 1.1979E-01 | -3.9692E-02 | 1.2E-02 | -2.1554E-03 |
| 11 | -5.0911 | -1.5382E-01 | 1.1245E-01 | -5.2424E-02 | 9.472E-03 | 5.0227E-04 | -2.508E-04 | -8.4759E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 65.92 | mm | 0.527 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.83 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 66.6506): weak element, printed radii too coarse
  (66.65 from the table against printed 65.92).
