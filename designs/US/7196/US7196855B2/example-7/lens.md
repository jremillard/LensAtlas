# Miniature camera lens, 3 elements, 4.35 mm, f/4.15

- lens: US7196855B2/example-7
- source: US7196855B2
- example: Example 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 4.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
4.35 mm at f/4.15.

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
| 1 | 3.239 | 1.1 | 1.525 / 56 | element 1, stop, asphere |
| 2 | -1.997 | 0.58 | air | asphere |
| 3 | -0.876 | 0.7 | 1.607 / 27 | element 2, asphere |
| 4 | -2.667 | 0.52 | air | asphere |
| 5 | 1.576 | 1.3 | 1.525 / 56 | element 3, asphere |
| 6 | 2.566 | 0.4 | air | asphere |
| 7 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.514386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.20933 | -3.82364E-02 | -2.63801E-02 | -6.10239E-02 | 1.83338E-02 | 0 |
| 2 | 1.90458 | -4.63123E-02 | -1.9777E-02 | 6.47328E-02 | -4.45104E-02 | 0 |
| 3 | -2.39028 | -2.30131E-01 | 2.17675E-01 | 1.70144E-01 | -3.53937E-01 | 1.51751E-01 |
| 4 | 1.7005 | -6.05383E-02 | 1.25158E-01 | -1.4591E-02 | -1.18824E-02 | 3.53296E-03 |
| 5 | -5.22303 | -3.24548E-02 | 4.8332E-03 | 2.0298E-04 | -2.19007E-04 | 1.07363E-05 |
| 6 | -1.26552 | -5.77008E-02 | 7.93873E-03 | -1.12663E-03 | 1.17517E-04 | -9.43985E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.518 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 2.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
