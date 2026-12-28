# Wide-angle lens, 5 elements, 1.938 mm, f/2.05

- lens: US9939610B2/embodiment-3
- source: US9939610B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.938
- f_number: 2.05
- half_field_deg: 72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 5 elements and 5 aspheric surfaces. The
focal length is 1.938 mm at f/2.05, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.6 | 1.5168 / 64.2 | element 1 |
| 2 | 6.3721 | 0.59 | air |  |
| 3 | 22.4715 | 0.5 | 1.5336 / 56.2 | element 2, asphere |
| 4 | 1.3247 | 1.21 | air | asphere |
| 5 | 7.6728 | 1.76 | 1.84666 / 23.8 | element 3 |
| 6 | -5.2725 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.0898 | 0.7 | 1.6345 / 23.9 | element 4, asphere |
| 9 | 0.8206 | 2.97 | 1.5336 / 56.2 | element 5, asphere |
| 10 | -2.2899 | 2.4153 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -304.111 | -1.23183E-02 | 2.215E-04 | 8.33625E-05 | 2.36602E-05 | -3.4864E-06 |
| 4 | -0.60794 | -1.63001E-02 | -1.06779E-02 | 3.45789E-04 | 8.85768E-04 | -1.87582E-04 |
| 8 | -4.12479 | -2.72077E-03 | 9.08087E-03 | -7.6353E-03 | 2.37777E-03 | 2.94662E-04 |
| 9 | -0.82836 | -1.05662E-01 | 3.02353E-02 | -3.19613E-02 | 2.51526E-02 | -7.3338E-03 |
| 10 | -3.64838 | -1.19424E-02 | 3.94125E-03 | 7.29866E-04 | -5.04016E-04 | 7.41959E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9375 | mm | 0.00775 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 72.0 deg | 2.2042 | mm | 0.0441 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
