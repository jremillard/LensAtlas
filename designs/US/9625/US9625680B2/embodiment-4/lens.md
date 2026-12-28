# Wide-angle lens, 5 elements, 2.79 mm, f/2.05

- lens: US9625680B2/embodiment-4
- source: US9625680B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2.05
- half_field_deg: 45.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.79 mm at f/2.05, with a half field of 45.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.797 | 0.376 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.795 | 0.044 | air | asphere |
| 3 | infinity | 0.281 | air | stop |
| 4 | 4.135 | 0.43 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.477 | 0.135 | air | asphere |
| 6 | -0.943 | 0.626 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.241 | 0.04 | air | asphere |
| 8 | 9.697 | 0.371 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.585 | 0.05 | air | asphere |
| 10 | 1.336 | 0.65 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.407 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.98616 | -1.133E-02 | -1.6612E-01 | -9.7745E-01 | 7.0109E+00 | -1.9168E+01 | 2.3054E+01 | -1.0562E+01 |
| 2 | 1 | -1.3834E-01 | -3.1947E-01 | 4.3708E+00 | -3.1066E+01 | 9.8574E+01 | -1.5142E+02 | 9.1587E+01 |
| 4 | 5 | -8.7731E-02 | -1.6465E+00 | 8.6125E+00 | -3.8862E+01 | 9.7613E+01 | -1.5035E+02 | 1.0362E+02 |
| 5 | -11.413 | 4.3373E-02 | -2.1073E+00 | 1.0357E+01 | -3.1763E+01 | 5.5495E+01 | -5.2869E+01 | 2.1152E+01 |
| 6 | -6.1161 | -3.4752E-01 | -7.0127E-01 | 6.5008E+00 | -1.2832E+01 | 1.1965E+01 | -5.5885E+00 | 1.0259E+00 |
| 7 | -0.39859 | -3.0266E+00 | 1.4216E+01 | -3.6008E+01 | 5.3665E+01 | -4.5518E+01 | 2.0338E+01 | -3.7356E+00 |
| 8 | -1 | -3.5553E+00 | 1.284E+01 | -2.7088E+01 | 3.2576E+01 | -2.1998E+01 | 7.8304E+00 | -1.155E+00 |
| 9 | -10 | -1.1414E+00 | 2.575E+00 | -3.5668E+00 | 2.8468E+00 | -1.2761E+00 | 3.019E-01 | -2.958E-02 |
| 10 | -23.828 | 1.7768E-01 | -1.7138E-01 | 7.5002E-02 | -1.8137E-02 | 2.3567E-03 | -1.3132E-04 | 0 |
| 11 | -10.735 | 7.7226E-02 | -5.9657E-02 | 1.9375E-02 | -3.4569E-03 | 3.2765E-04 | -1.3322E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.61 | mm | 0.221 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.01 | mm | 0.112 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.04 | mm | 0.0723 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
