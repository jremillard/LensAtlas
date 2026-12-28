# Miniature camera lens, 4 elements, 5.64 mm, f/2.88

- lens: US8130455B2/example-1
- source: US8130455B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.64
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit, and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
5.64 mm at f/2.88.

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
| 1 | infinity | -0.06 | air | stop |
| 2 | 2.382 | 1.19 | 1.5447 / 56.2 | element 1, asphere |
| 3 | 96.254 | 0.05 | air | asphere |
| 4 | 4.556 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.262 | 1.12 | air | asphere |
| 6 | -10.912 | 1.12 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.535 | 0.52 | air | asphere |
| 8 | -4.671 | 0.5 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 2.38 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.917498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.17727 | -1.521E-03 | 1.1019E-03 | -3.6848E-04 | 5.0447E-05 | 0 | 0 |
| 3 | 23.707 | 1.5978E-02 | 9.5396E-03 | 1.7697E-03 | -1.4449E-03 | 0 | 0 |
| 4 | 5.2585 | -1.6581E-02 | 1.1304E-02 | -3.1459E-03 | 5.0945E-03 | -2.4661E-03 | 0 |
| 5 | -1.6756 | 3.0202E-03 | 8.2746E-03 | -7.3739E-03 | 9.4336E-03 | -3.079E-03 | 0 |
| 6 | 25.783 | 3.6215E-03 | 3.3843E-03 | -6.1578E-04 | 9.2169E-05 | 1.5509E-07 | 0 |
| 7 | -4.0596 | -3.2417E-02 | 1.4084E-02 | -1.9511E-03 | 3.0088E-04 | -3.4822E-05 | 0 |
| 8 | -1.1045 | -2.3174E-02 | 8.1874E-03 | -4.0379E-04 | -1.9184E-04 | 3.7065E-05 | -2.0832E-06 |
| 9 | -15.709 | -3.0476E-02 | 6.126E-03 | -8.0434E-04 | 5.47E-05 | -1.8185E-06 | 2.004E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.64 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.92 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
