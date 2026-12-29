# Miniature camera lens, 5 elements, 4.05 mm

- lens: US8976466B2/example-10
- source: US8976466B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.05 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 2.202 | 0.66 | 1.70904 / 53 | element 1, asphere |
| 3 | -7.303 | 0.04 | air | asphere |
| 4 | 9.255 | 0.29 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.447 | 0.36 | air | asphere |
| 6 | 7.188 | 0.67 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -5.339 | 0.49 | air | asphere |
| 8 | -1.489 | 0.41 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.929 | 0.26 | air | asphere |
| 10 | -18.014 | 0.52 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.609 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.082 | 1.07486E-02 | -6.78068E-03 | 6.1698E-03 | 0 | 0 |
| 3 | -212.704 | 4.11002E-02 | -1.25773E-02 | 8.42077E-03 | 0 | 0 |
| 4 | -0.168 | -5.44036E-03 | 7.22382E-02 | -6.70269E-02 | 1.88383E-02 | 0 |
| 5 | -0.57 | -1.36668E-01 | 2.02153E-01 | -1.50848E-01 | 3.78136E-02 | 0 |
| 6 | -92.007 | 2.1774E-02 | -2.05403E-02 | 4.98953E-02 | -1.85936E-02 | 0 |
| 7 | -74.224 | -6.50176E-02 | 5.00292E-02 | -4.20018E-02 | 1.61884E-02 | 0 |
| 8 | 0 | 1.72886E-02 | 8.90787E-02 | -4.88479E-02 | 1.60684E-02 | -1.86802E-03 |
| 9 | -2.143 | -1.34593E-02 | 3.45396E-03 | 2.40948E-02 | -5.95315E-03 | -2.47719E-04 |
| 10 | 0 | -3.44973E-02 | -6.29865E-03 | 1.88036E-03 | 7.39659E-04 | -1.48776E-04 |
| 11 | -11.896 | -5.47053E-02 | 1.29918E-02 | -3.58227E-03 | 5.19652E-04 | -3.30892E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
