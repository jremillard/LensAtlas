# Miniature camera lens, 3 elements, 4.59 mm, f/4.12

- lens: US7486328B2/example-1
- source: US7486328B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.59
- f_number: 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Picture-taking lens, image
pick-up unit and hand-held device". It has 3 elements and 6 aspheric surfaces. The focal length is
4.59 mm at f/4.12.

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
| 1 | 1.27 | 0.89 | 1.5318 / 56 | element 1, asphere |
| 2 | 2.656 | 0.17 | air | asphere |
| 3 | infinity | 0.7 | air | stop in the patent, stop |
| 4 | -1.111 | 0.95 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -0.97 | 0.1 | air | 4 in the patent, asphere |
| 6 | -6.226 | 1.04 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 5.324 | 0.4 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.730103 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.2484 | -4.2007E-03 | -2.2611E-02 | 5.2981E-02 | -6.1151E-02 | 2.7607E-02 | 0 |
| 2 | 8.5303 | -2.7643E-02 | 7.8486E-02 | -5.1101E-02 | -1.0351E-01 | 0 | 0 |
| 4 | 0.87905 | -5.584E-02 | 3.4312E-01 | -6.7005E-01 | 3.3032E-01 | 0 | 0 |
| 5 | -2.6574 | -1.1663E-01 | 1.2938E-01 | -9.6241E-02 | 2.6012E-02 | -2.6779E-03 | 0 |
| 6 | -50 | 5.1573E-02 | -2.0672E-02 | 4.4783E-03 | -4.9205E-04 | 1.4126E-05 | 4.0708E-08 |
| 7 | -50 | -6.6118E-02 | 2.2108E-02 | -4.5835E-03 | 4.9515E-04 | -1.5855E-05 | -1.3048E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.59 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.8 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
