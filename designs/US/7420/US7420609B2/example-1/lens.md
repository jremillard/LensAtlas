# Miniature camera lens, 3 elements, 3.81 mm, f/2.88

- lens: US7420609B2/example-1
- source: US7420609B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pick-up lens, image
pick-up unit, and mobile terminal provided with this image pick-up unit". It has 3 elements and 6
aspheric surfaces. The focal length is 3.81 mm at f/2.88.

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
| 1 | 1.818 | 1 | 1.5318 / 56 | element 1, asphere |
| 2 | 3.713 | 0.25 | air | asphere |
| 3 | infinity | 0.62 | air | stop in the patent, stop |
| 4 | -1.687 | 1.22 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.9 | 0.1 | air | 4 in the patent, asphere |
| 6 | 6.8 | 0.78 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 1.534 | 1.646927 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.91572 | -3.857E-03 | 1.1925E-03 | 1.5434E-03 | -1.0585E-03 | 0 |
| 2 | 19.004 | 1.4293E-03 | 6.6467E-02 | -1.0545E-01 | -2.101E-02 | 0 |
| 4 | -0.19422 | -2.567E-02 | -2.352E-01 | 3.4025E-01 | -7.1481E-02 | 0 |
| 5 | -2.8233 | -2.1793E-01 | 1.3119E-01 | -8.5911E-02 | 2.6341E-02 | 6.505E-04 |
| 6 | -97.657 | -6.2544E-02 | 3.0029E-02 | -4.5729E-03 | -2.419E-04 | 5.366E-05 |
| 7 | -10.932 | -6.9262E-02 | 1.6497E-02 | -1.8007E-03 | -1.619E-05 | 1.1347E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.305 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, conic constants.
