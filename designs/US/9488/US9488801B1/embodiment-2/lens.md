# Miniature camera lens, 4 elements, 3.482 mm, f/2.2

- lens: US9488801B1/embodiment-2
- source: US9488801B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.482
- f_number: 2.2
- half_field_deg: 40.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.482 mm at
f/2.2, with a half field of 40.73 degrees.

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
- Half field: 40.7309 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 1.618984 | 0.759 | 1.544 / 56.09 | element 1, asphere |
| 3 | 10.697639 | 0.042 | air | asphere |
| 4 | 5.17889 | 0.238 | 1.642 / 22.46 | element 2, asphere |
| 5 | 3.197627 | 0.504 | air | asphere |
| 6 | -2.470538 | 0.983 | 1.535 / 56.07 | element 3, asphere |
| 7 | -0.920237 | 0.077 | air | asphere |
| 8 | 2.904419 | 0.482 | 1.515 / 56.55 | element 4, asphere |
| 9 | 0.774215 | 0.365 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.13 |  |
| 11 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1152441 | -4.507082E-02 | 2.000155E-01 | -7.132974E-01 | 1.141823E+00 | -9.623379E-01 | 2.524847E-01 | 0 |
| 3 | -6.466962 | -2.655603E-01 | -8.582998E-01 | 3.601505E+00 | -5.997327E+00 | 4.748236E+00 | -1.500314E+00 | 0 |
| 4 | -20.09489 | -1.562386E-01 | -1.230106E+00 | 4.884005E+00 | -7.919087E+00 | 6.259639E+00 | -1.939904E+00 | 0 |
| 5 | 6.598891 | 2.991276E-02 | -4.000233E-01 | 1.419484E+00 | -2.10867E+00 | 1.498087E+00 | -3.836946E-01 | 0 |
| 6 | 5.396435 | 9.264489E-02 | -5.537761E-01 | 1.919923E+00 | -4.348389E+00 | 6.075389E+00 | -4.519205E+00 | 1.387331E+00 |
| 7 | -1.350377 | 6.861806E-02 | 1.224484E-01 | -8.675427E-01 | 1.823309E+00 | -2.146705E+00 | 1.54591E+00 | -6.646044E-01 |
| 8 | 0 | -1.83776E-01 | -1.769283E-01 | 4.489596E-01 | -5.13878E-01 | 3.501374E-01 | -1.47304E-01 | 3.724658E-02 |
| 9 | -3.169782 | -1.510657E-01 | 9.5012E-02 | -4.28765E-02 | 1.011704E-02 | -4.116073E-04 | -3.522061E-04 | 7.50638E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 3.124122E-03 | -2.015581E-03 |
| 7 | 1.555718E-01 | -1.523912E-02 |
| 8 | -5.143568E-03 | 0 |
| 9 | -4.824882E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4817 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.395 | mm | 0.0272 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.547 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.239 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.216 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.7309 deg | 3.046 | mm | 0.0609 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Surfaces 8 and 9 are unreliable: their printed A20 values (E+01) are impossible and are left out,
  and the two surfaces do not reproduce the patent's inflection-point table (surfaces 2 to 7 do), so
  off-axis drawings of the last element are wrong.
- **Doubtful value** `f_element2` (calculated -13.6609): printed -13.547 is at the 555 nm reference
  wavelength, the indices are d-line (-13.661 calculated).
- **Doubtful value** `ih` (calculated 4.51589): printed HOI is 3.046 (4.45/1.46093); the printed
  coefficients of surfaces 8 and 9 are wrong somewhere and the chief ray lands at 4.52.
