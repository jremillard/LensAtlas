# Miniature camera lens, 3 elements, 2.82 mm, f/2.88

- lens: US7602560B2/example-2
- source: US7602560B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.82 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 0.912 | 0.57 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | 1.342 | 0.4 | air | 2 in the patent, asphere |
| 4 | 4.796 | 0.5 | 1.58913 / 61.2 | 3 in the patent, element 2, asphere |
| 5 | 2.251 | 0.25 | air | 4 in the patent, asphere |
| 6 | 1.548 | 0.76 | 1.58913 / 61.2 | 5 in the patent, element 3, asphere |
| 7 | 2.087 | 0.28 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.180249 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.1712 | 3.5319E-01 | 5.9309E-01 | -3.8765E+00 | 1.6028E+01 | -2.3602E+01 |
| 3 | 1.9031 | 1.3795E-01 | 1.0257E+00 | -8.2172E+00 | 4.5139E+01 | -6.8786E+01 |
| 4 | -13.064 | -2.1402E-01 | 4.2196E-01 | -1.1051E+00 | 1.2848E+00 | -4.0354E-01 |
| 5 | -30 | -1.8132E-01 | 3.349E-01 | -3.9312E-01 | 2.3427E-01 | -5.7451E-02 |
| 6 | -9.9406 | -1.8351E-01 | 5.8356E-02 | 2.6167E-02 | -2.459E-02 | 4.8367E-03 |
| 7 | -11.267 | -9.5574E-02 | -7.6973E-03 | 6.7328E-03 | -2.6532E-04 | -3.4709E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.18 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
