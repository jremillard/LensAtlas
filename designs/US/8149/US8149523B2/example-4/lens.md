# Miniature camera lens, 4 elements, 4.15 mm, f/2.88

- lens: US8149523B2/example-4
- source: US8149523B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.15 mm at f/2.88.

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
| 1 | infinity | 0 | air | stop |
| 2 | 1.937 | 0.771 | 1.5891 / 61.2 | element 1, asphere |
| 3 | 38.199 | 0.05 | air | asphere |
| 4 | 3.749 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.843 | 0.634 | air | asphere |
| 6 | -8.362 | 0.736 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -2.261 | 0.819 | air | asphere |
| 8 | 1.831 | 0.462 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.965 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.329306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.038718 | 1.4489E-03 | 2.9053E-04 | 1.1852E-03 | 0 | 0 |
| 3 | -30 | -4.6153E-03 | 6.4417E-02 | -2.9302E-02 | 0 | 0 |
| 4 | -9.4872 | -1.7413E-02 | 4.444E-02 | 2.5044E-02 | -3.0185E-02 | 0 |
| 5 | -1.3412 | -2.6524E-04 | 2.009E-02 | -6.7957E-03 | 3.9536E-02 | -2.5034E-02 |
| 6 | 18.5 | -7.907E-03 | 2.27E-02 | -1.3006E-02 | 3.0632E-03 | 5.0448E-05 |
| 7 | 0.16179 | -1.1007E-02 | 2.8214E-02 | -5.455E-03 | 4.1053E-03 | -1.1456E-03 |
| 8 | -30 | -1.4995E-01 | 4.739E-02 | -6.2134E-03 | 3.8209E-04 | -1.0089E-05 |
| 9 | -7.8018 | -6.3772E-02 | 1.2885E-02 | -2.3962E-03 | 3.0047E-04 | -1.5595E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.33 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.835 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
