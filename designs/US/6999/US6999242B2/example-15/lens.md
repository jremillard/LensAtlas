# Camera lens, 7 elements, 1 mm, f/2.77

- lens: US6999242B2/example-15
- source: US6999242B2
- example: Numerical Example 15, TABLE-US-00046 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.77
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.77, with a half
field of 30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.859 | 0.23 | 1.80238 / 40.7 | element 1 |
| 2 | 0.886 | 0.35 | air | asphere |
| 3 | 1.689 | 0.38 | 1.84666 / 23.9 | element 2 |
| 4 | 5.373 | 2.98 | air |  |
| 5 | infinity | 0.12 | air | stop |
| 6 | 0.868 | 0.4 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 2.419 | 0.11 | 1.647689 / 33.8 | element 4 |
| 8 | 0.732 | 0.12 | air |  |
| 9 | 1.89 | 0.09 | 1.84666 / 23.9 | element 5 |
| 10 | 1.093 | 0.33 | 1.603112 / 60.6 | element 6 |
| 11 | -3.344 | 0.83 | air |  |
| 12 | 2.445 | 0.27 | 1.48749 / 70.2 | element 7 |
| 13 | -37.684 | 0.45 | air |  |
| 14 | infinity | 0.46 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.384195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.55665 | 1.4761E-01 | -2.95829E-02 | 3.79213E-02 | -5.88716E-02 | 3.154797E-02 |
| 6 | -0.10239 | -5.07761E-02 | -3.18134E-02 | -5.79304E-02 | -2.08294E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00046 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
