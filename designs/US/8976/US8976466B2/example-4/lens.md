# Miniature camera lens, 5 elements, 4.88 mm

- lens: US8976466B2/example-4
- source: US8976466B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.88 mm.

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
- Field: image heights up to 3.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 2.741 | 0.52 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -14.448 | 0.2 | air | asphere |
| 4 | 4.952 | 0.3 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.812 | 0.25 | air | asphere |
| 6 | 4.282 | 0.59 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 500 | 0.84 | air | asphere |
| 8 | -2.262 | 0.7 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.153 | 0.37 | air | asphere |
| 10 | 5.007 | 0.61 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.32 | 0.75 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.279 | -1.79037E-03 | -8.03611E-04 | 1.0241E-03 | 0 | 0 | 0 |
| 3 | -6.609 | -1.57927E-02 | 5.05025E-02 | -4.07441E-02 | 1.26222E-02 | 0 | 0 |
| 4 | -64.772 | -6.44405E-02 | 1.49442E-01 | -1.18136E-01 | 3.30511E-02 | 0 | 0 |
| 5 | -8.807 | -5.75049E-03 | 7.65993E-02 | -5.89296E-02 | 1.36525E-02 | 0 | 0 |
| 6 | -44.123 | 3.34671E-02 | -4.13955E-02 | 3.10495E-02 | -5.8184E-03 | -6.08447E-04 | 0 |
| 7 | -531.932 | 5.34756E-03 | 2.51172E-03 | -1.41412E-02 | 6.90857E-03 | -3.90127E-04 | 0 |
| 8 | -0.22 | -1.30213E-02 | 2.01165E-02 | -3.29704E-03 | -2.85694E-04 | -3.91144E-04 | 8.96023E-05 |
| 9 | -1.592 | 1.24602E-03 | -1.09644E-02 | 7.49208E-03 | -1.9325E-04 | -2.67655E-04 | 1.30913E-05 |
| 10 | -103.807 | -2.01088E-02 | 1.88936E-03 | 2.03766E-04 | -3.98138E-05 | 2.017E-06 | -2.88183E-08 |
| 11 | -5.909 | -2.77692E-02 | 4.79349E-03 | -6.73609E-04 | 5.54594E-05 | -2.17374E-06 | 2.81129E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
