# Miniature camera lens, 4 elements, 4.75 mm, f/3.2

- lens: US7215492B2/example-4
- source: US7215492B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal provided with image pickup apparatus". It has 4 elements and 6
aspheric surfaces. The focal length is 4.75 mm at f/3.2.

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
| 1 | infinity | 0.1 | air | stop in the patent, stop |
| 2 | 3.4 | 0.95 | 1.58913 / 61.2 | 1 in the patent, element 1, asphere |
| 3 | -53.442 | 0.49 | air | 2 in the patent, asphere |
| 4 | 10.504 | 0.6 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | 2.607 | 0.36 | air | 4 in the patent, conic |
| 6 | 15.046 | 1.41 | 1.5318 / 56 | 5 in the patent, element 3, conic |
| 7 | -1.556 | 0.36 | air | 6 in the patent, asphere |
| 8 | 5.353 | 0.75 | 1.583 / 30 | 7 in the patent, element 4, asphere |
| 9 | 1.348 | 0.6 | air | 8 in the patent, asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.1 | 9 in the patent |
| 11 | infinity | 0.663734 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 5.4358 | -2.2598E-02 | 7.0512E-03 | -1.2423E-02 | 0 | 0 |
| 3 | -50 | -4.2476E-03 | 1.0331E-02 | 0 | 0 | 0 |
| 4 | 33.549 | -5.9963E-02 | 2.2155E-02 | -1.3759E-03 | 0 | 0 |
| 5 | -10.525 | 0 | 0 | 0 | 0 | 0 |
| 6 | 50 | 0 | 0 | 0 | 0 | 0 |
| 7 | -4.343 | -4.7424E-02 | 1.5084E-02 | -3.0154E-03 | 4.1085E-04 | 4.7479E-05 |
| 8 | -0.65973 | -8.4731E-02 | 1.4086E-02 | -1.2273E-03 | 7.2494E-05 | -2.0434E-05 |
| 9 | -4.9281 | -4.6516E-02 | 8.3946E-03 | -1.0675E-03 | 6.7472E-05 | -2.4651E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.66 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.88 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, conic constants, aspheric terms.
