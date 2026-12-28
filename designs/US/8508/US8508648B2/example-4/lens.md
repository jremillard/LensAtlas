# Miniature camera lens, 4 elements, 3.577 mm, f/2.75

- lens: US8508648B2/example-4
- source: US8508648B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.577
- f_number: 2.75
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.577 mm at f/2.75, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.964 | 0.6704 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 10.021 | 0.1307 | air | asphere |
| 4 | 4.5 | 0.28 | 1.6142 / 26 | element 2, asphere |
| 5 | 2.722 | 0.5757 | air | asphere |
| 6 | -1.963 | 0.4581 | 1.5434 / 56 | element 3, asphere |
| 7 | -1.314 | 0.1278 | air | asphere |
| 8 | 2.298 | 0.7101 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.9 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 11 | infinity | 1.0512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9918511 | -1.957852E-03 | -1.31448E-01 | 2.195975E-01 | -2.331107E-01 | 0 | 0 | 0 |
| 3 | 0 | -2.266445E-01 | -6.509532E-02 | 9.652916E-03 | -4.890732E-02 | 0 | 0 | 0 |
| 4 | 0 | -3.614299E-01 | -2.35831E-01 | 2.731155E-01 | -6.868279E-02 | 0 | 0 | 0 |
| 5 | 4.658208 | -1.699714E-01 | -2.806178E-01 | 5.693611E-01 | -6.211758E-01 | 3.698189E-01 | -1.158143E-01 | 0 |
| 6 | -10.31219 | -1.109788E-01 | 8.764705E-02 | -8.00096E-02 | -9.543576E-02 | 2.917394E-01 | -2.662451E-01 | 7.679792E-02 |
| 7 | -0.5588321 | -2.68377E-01 | 7.608248E-01 | -1.112022E+00 | 8.084299E-01 | -1.272411E-01 | -1.076784E-01 | 3.808153E-02 |
| 8 | -37.81407 | -1.52421E-01 | 1.080195E-01 | -5.165639E-02 | 1.820386E-02 | -4.107256E-03 | 4.023927E-04 | 0 |
| 9 | -6.010517 | -1.571072E-01 | 1.010521E-01 | -5.123586E-02 | 1.761692E-02 | -3.912575E-03 | 4.997289E-04 | -2.863251E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.577 | mm | 0.0143 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
