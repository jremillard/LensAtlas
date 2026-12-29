# Miniature camera lens, 5 elements, 3.88 mm

- lens: US8976466B2/example-5
- source: US8976466B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm.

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
- Field: image heights up to 2.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 1.78 | 0.62 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -19.519 | 0.1 | air | asphere |
| 4 | 9.592 | 0.3 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.88 | 0.28 | air | asphere |
| 6 | 3.592 | 0.43 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 10.75 | 0.49 | air | asphere |
| 8 | -2.305 | 0.63 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.949 | 0.27 | air | asphere |
| 10 | 5.894 | 0.43 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.097 | 0.62 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.947 | 1.73926E-02 | 1.73904E-02 | -4.66447E-03 | 0 | 0 |
| 3 | 0.076 | -1.11541E-02 | 1.72217E-01 | -2.32228E-01 | 8.61042E-02 | 0 |
| 4 | -34.106 | -1.02241E-01 | 3.53432E-01 | -4.68458E-01 | 1.88533E-01 | 0 |
| 5 | -8.046 | -6.98161E-04 | 2.1168E-01 | -2.73586E-01 | 1.15204E-01 | 0 |
| 6 | -37.662 | 2.04232E-02 | -9.25024E-02 | 8.9444E-02 | -3.01788E-02 | 0 |
| 7 | -94.854 | -8.84589E-03 | -1.83717E-02 | -2.34008E-02 | 1.35782E-02 | 0 |
| 8 | -0.651 | -4.3769E-03 | 3.74029E-02 | -1.6302E-02 | -9.45924E-03 | 2.37869E-03 |
| 9 | -2.207 | -6.80801E-03 | -2.32755E-02 | 3.07158E-02 | -7.09722E-03 | -2.22422E-04 |
| 10 | -508.945 | -3.78877E-02 | 1.19698E-03 | 1.02665E-03 | -1.62292E-04 | 5.0318E-06 |
| 11 | -7.412 | -4.98596E-02 | 1.19625E-02 | -3.04503E-03 | 3.63173E-04 | -1.93274E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
