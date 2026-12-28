# Miniature camera lens, 3 elements, 4.451 mm, f/2.82

- lens: US7196855B2/example-4
- source: US7196855B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.451
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
4.451 mm at f/2.82.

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
| 1 | infinity | 0.2 | air | stop in the patent, stop |
| 2 | 3.796 | 1.5 | 1.5304 / 56 | 1 in the patent, element 1, asphere |
| 3 | -2.602 | 0.51 | air | 2 in the patent, asphere |
| 4 | -1.115 | 1 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | -3.299 | 0.25 | air | 4 in the patent, asphere |
| 6 | 1.592 | 1.2 | 1.5304 / 56 | 5 in the patent, element 3, asphere |
| 7 | 2.698 | 2.076025 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.7034 | -6.3582E-03 | -1.2005E-02 | 4.6051E-03 | -5.78E-03 | 0 |
| 3 | 1.4401 | 7.6501E-03 | 6.6607E-03 | -1.1452E-02 | 2.3315E-03 | 0 |
| 4 | -3.2788 | -1.4018E-02 | 2.3991E-02 | -1.2591E-02 | -1.0571E-03 | 1.2895E-03 |
| 5 | -1.8023 | 1.818E-02 | 5.0794E-03 | -4.4435E-04 | -3.5516E-04 | 9.4022E-05 |
| 6 | -3.8573 | 7.5242E-03 | -4.0947E-03 | 1.9966E-04 | -1.5656E-05 | 5.3691E-07 |
| 7 | -1.2933 | -1.2226E-02 | 1.8232E-04 | -6.7207E-04 | 1.2108E-04 | -6.7354E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.451 | mm | 0.0178 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.078 | mm | 0.00831 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.71 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
