# Wide-angle lens, 5 elements, 2.81 mm, f/2.15

- lens: US9625680B2/embodiment-5
- source: US9625680B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2.15
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.81 mm at f/2.15, with a half field of 46 degrees.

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
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.117 | 0.343 | 1.542 / 62.9 | element 1, asphere |
| 2 | 4.84 | 0.03 | air | asphere |
| 3 | infinity | 0.278 | air | stop |
| 4 | 4.523 | 0.431 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.533 | 0.274 | air | asphere |
| 6 | -0.844 | 0.495 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.11 | 0.04 | air | asphere |
| 8 | 16.603 | 0.35 | 1.65 / 21.4 | element 4, asphere |
| 9 | 5.754 | 0.05 | air | asphere |
| 10 | 1.127 | 0.594 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.374 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.79025 | -3.1713E-02 | -4.1228E-01 | 8.5935E-01 | -6.3456E-01 | -3.2492E+00 | 7.1155E+00 | -4.416E+00 |
| 2 | 10.835 | -1.943E-01 | 1.728E-02 | -2.7308E-01 | -4.3511E+00 | 1.8437E+01 | -2.6357E+01 | 1.2216E+01 |
| 4 | 5 | -1.8965E-01 | 2.3297E-01 | -4.7428E+00 | 2.34E+01 | -6.6749E+01 | 8.8459E+01 | -4.094E+01 |
| 5 | -11.413 | -2.1081E-01 | 3.3912E-01 | -1.5459E+00 | 1.848E+00 | 1.3532E+00 | -5.92E+00 | 4.2328E+00 |
| 6 | -5.2817 | -5.5314E-01 | -3.6776E-02 | 1.8917E+00 | 1.1129E+00 | -7.6606E+00 | 7.684E+00 | -2.5026E+00 |
| 7 | -0.53978 | -2.9491E+00 | 1.3877E+01 | -3.6761E+01 | 5.8171E+01 | -5.2208E+01 | 2.4552E+01 | -4.7277E+00 |
| 8 | -1 | -3.4759E+00 | 1.1887E+01 | -2.4215E+01 | 2.8731E+01 | -1.9415E+01 | 7.0065E+00 | -1.0658E+00 |
| 9 | -10 | -1.2743E+00 | 2.7904E+00 | -3.8252E+00 | 3.0804E+00 | -1.4111E+00 | 3.4415E-01 | -3.4988E-02 |
| 10 | -17.094 | 2.097E-01 | -2.1275E-01 | 1.0002E-01 | -2.5749E-02 | 3.4731E-03 | -1.9281E-04 | 0 |
| 11 | -7.5372 | 9.8525E-02 | -8.5732E-02 | 3.2328E-02 | -6.5673E-03 | 6.8757E-04 | -2.9349E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.64 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.92 | mm | 0.151 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.73 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
