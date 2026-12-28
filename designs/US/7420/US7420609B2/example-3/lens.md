# Miniature camera lens, 3 elements, 4.41 mm, f/2.88

- lens: US7420609B2/example-3
- source: US7420609B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pick-up lens, image
pick-up unit, and mobile terminal provided with this image pick-up unit". It has 3 elements and 6
aspheric surfaces. The focal length is 4.41 mm at f/2.88.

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
| 1 | 2.109 | 1.15 | 1.5318 / 56 | element 1, asphere |
| 2 | 4.408 | 0.27 | air | asphere |
| 3 | infinity | 0.76 | air | stop in the patent, stop |
| 4 | -1.876 | 1.35 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.008 | 0.1 | air | 4 in the patent, asphere |
| 6 | 6.557 | 0.82 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 1.644 | 0.38 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.583 / 30 | 7 in the patent |
| 9 | infinity | 1.272821 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.99764 | -2.398E-03 | -1.1126E-03 | 7.9193E-04 | 4.5128E-04 | -5.1195E-04 |
| 2 | 22.332 | -7.2924E-03 | 5.6445E-02 | -8.5386E-02 | 1.3287E-03 | 0 |
| 4 | -0.0374 | -1.1489E-02 | -1.2853E-01 | 1.5021E-01 | -2.7677E-02 | 0 |
| 5 | -2.6284 | -1.3746E-01 | 5.858E-02 | -2.9805E-02 | 7.7157E-03 | 1.8091E-04 |
| 6 | -100 | -5.3243E-02 | 2.0895E-02 | -2.4899E-03 | -1.8375E-04 | 3.051E-05 |
| 7 | -10.581 | -5.7551E-02 | 1.2551E-02 | -1.317E-03 | 1.867E-05 | -1.9949E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.27 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.705 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, conic constants.
