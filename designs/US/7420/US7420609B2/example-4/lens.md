# Miniature camera lens, 3 elements, 5.42 mm, f/2.88

- lens: US7420609B2/example-4
- source: US7420609B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pick-up lens, image
pick-up unit, and mobile terminal provided with this image pick-up unit". It has 3 elements and 6
aspheric surfaces. The focal length is 5.42 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.432 | 1.25 | 1.58913 / 61.2 | element 1, asphere |
| 2 | 4.926 | 0.52 | air | asphere |
| 3 | infinity | 0.75 | air | stop in the patent, stop |
| 4 | -2.249 | 2 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.234 | 0.1 | air | 4 in the patent, asphere |
| 6 | 7.304 | 0.85 | 1.607 / 27 | 5 in the patent, element 3, asphere |
| 7 | 1.966 | 0.74 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.2 | air | 8 in the patent |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | 9 in the patent |
| 11 | infinity | 1.007897 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.67389 | -4.8201E-04 | -1.1992E-04 | 6.5589E-05 | -3.2615E-05 | 5.2656E-06 |
| 2 | 8.4919 | 7.0383E-03 | -4.8649E-03 | 4.6758E-03 | -1.0594E-03 | 0 |
| 4 | 2.23973 | -3.2319E-03 | -2.5449E-02 | 1.18E-02 | 8.6429E-03 | 0 |
| 5 | -3.1315 | -7.734E-02 | 2.1864E-02 | -7.0491E-03 | 1.072E-03 | -4.7128E-05 |
| 6 | 2.60826 | -3.4144E-02 | 5.866E-03 | -4.5776E-04 | 1.2489E-05 | -1.0462E-06 |
| 7 | -9.48188 | -2.3816E-02 | 2.9913E-03 | -2.4494E-04 | 1.285E-05 | -6.9757E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 3.3 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
