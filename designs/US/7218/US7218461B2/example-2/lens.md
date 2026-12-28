# Miniature camera lens, 3 elements, 3.89 mm, f/3.29

- lens: US7218461B2/example-2
- source: US7218461B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 3.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.89 mm at f/3.29.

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
| 1 | 1.174 | 0.89 | 1.5318 / 56 | element 1, asphere |
| 2 | 2.608 | 0.11 | air | asphere |
| 3 | infinity | 0.52 | air | stop in the patent, stop |
| 4 | -1.262 | 0.94 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.941 | 0.8 | air | 4 in the patent, asphere |
| 6 | -1.054 | 0.73 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | -2.926 | 0.418203 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.046337 | 2.0222E-02 | -2.6098E-02 | 8.643E-02 | 1.1639E-02 | -1.4477E-01 | 1.2455E-01 |
| 2 | 7.2035 | 1.0281E-02 | 1.5945E-02 | 1.3162E-01 | -4.5934E-01 | -5.779E-04 | 0 |
| 4 | 1.5762 | -1.6519E-01 | -2.3168E-01 | 9.2563E-01 | -2.0359E+00 | 8.7263E-01 | 0 |
| 5 | -2.1435 | -2.2005E-01 | 8.4845E-02 | -4.922E-02 | 9.8624E-03 | 1.4301E-02 | 0 |
| 6 | -1.3546 | 1.098E-01 | -1.5939E-02 | 6.0548E-04 | -1.4235E-04 | 8.4929E-05 | -9.5326E-06 |
| 7 | -15.362 | -6.3874E-02 | 2.3641E-02 | -5.0596E-03 | 3.8773E-04 | 2.3086E-05 | -3.1329E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.42 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.295 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
