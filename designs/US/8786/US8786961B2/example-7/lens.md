# Miniature camera lens, 6 elements, 5.21 mm, f/2

- lens: US8786961B2/example-7
- source: US8786961B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.21
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 5.21 mm at f/2.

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
| 1 | infinity | -0.23 | air | stop |
| 2 | 2.797 | 0.79 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -36.787 | 0.08 | air | asphere |
| 4 | 2.659 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.72 | 0.62 | air | asphere |
| 6 | 9.377 | 0.28 | 1.632 / 23.4 | element 3, asphere |
| 7 | 5.646 | 0.27 | air | asphere |
| 8 | 8.112 | 0.84 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 4.384 | 0.17 | air | asphere |
| 10 | 13.225 | 0.92 | 1.5447 / 56.2 | element 5, asphere |
| 11 | -1.112 | 0.1 | air | asphere |
| 12 | 3.666 | 0.43 | 1.5447 / 56.2 | element 6, asphere |
| 13 | 0.896 | 0.9 | air | asphere |
| 14 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 15 | infinity | 1.007936 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32031 | 2.1931E-03 | -8.5024E-04 | -1.5149E-03 | 1.2539E-03 | -6.237E-04 | 0 | 0 |
| 3 | -15.712 | -1.4633E-02 | 1.9738E-02 | -1.7361E-02 | 5.4856E-03 | -8.7755E-04 | 0 | 0 |
| 4 | -10.083 | -1.8935E-02 | 1.3987E-02 | -1.1393E-02 | 2.2299E-03 | 7.7526E-05 | 0 | 0 |
| 5 | -4.1479 | 5.2794E-03 | 1.3267E-03 | -2.6069E-03 | 1.1362E-04 | 3.7123E-05 | 0 | 0 |
| 6 | -19.597 | -3.0462E-02 | -3.1842E-03 | -7.8711E-04 | 1.3449E-03 | -7.6426E-05 | 0 | 0 |
| 7 | -17.362 | -2.6732E-02 | -4.1118E-03 | 1.8139E-03 | -1.7611E-04 | 2.9369E-04 | 0 | 0 |
| 8 | -30 | -2.6324E-02 | 5.1254E-03 | -2.0517E-04 | 1.0001E-04 | -1.7123E-05 | 0 | 0 |
| 9 | -21.621 | -1.9178E-02 | -1.8855E-03 | -7.0819E-04 | 1.1499E-05 | 2.0357E-05 | 0 | 0 |
| 10 | 30 | -4.5519E-03 | -3.6707E-03 | -3.4115E-04 | 8.099E-06 | 9.841E-06 | 0 | 0 |
| 11 | -5.5296 | -2.8693E-02 | 1.1687E-02 | -2.1557E-03 | 4.846E-04 | -5.2305E-05 | -1.5443E-06 | 3.7189E-07 |
| 12 | -10.487 | -5.6451E-02 | 8.1336E-03 | -4.872E-04 | 2.7141E-06 | 5.0363E-06 | -4.3964E-07 | 0 |
| 13 | -5.068 | -3.7386E-02 | 5.9974E-03 | -7.292E-04 | 4.5597E-05 | -1.2092E-06 | 1.0773E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.21 | mm | 0.0208 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.01 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
