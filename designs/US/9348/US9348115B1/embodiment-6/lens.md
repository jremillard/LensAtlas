# Wide-angle lens, 5 elements, 1.41 mm, f/2.02

- lens: US9348115B1/embodiment-6
- source: US9348115B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.41
- f_number: 2.02
- half_field_deg: 88.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 8 aspheric surfaces. The focal
length is 1.41 mm at f/2.02, with a half field of 88.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 88.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 0.802 | 1.724 / 38.1 | element 1 |
| 2 | 2.38 | 2.081 | air |  |
| 3 | -5.724 | 1.87 | 1.614 / 25.6 | element 2, asphere |
| 4 | -2.683 | 0.394 | air | asphere |
| 5 | infinity | 0.268 | air | stop |
| 6 | 3.621 | 0.997 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.105 | 0.211 | air | asphere |
| 8 | -0.465 | 0.3 | 1.614 / 25.6 | element 4, asphere |
| 9 | -2.286 | 0.05 | air | asphere |
| 10 | 1.24 | 1.327 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.717 | 0.45 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.45 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 10.567 | 2.2651E-03 | -2.5048E-02 | 1.3541E-02 | -3.9657E-03 | 6.7219E-04 |
| 4 | -3.3295 | -4.2436E-02 | 1.8644E-02 | -5.8451E-03 | 1.2813E-03 | -2.3265E-04 |
| 6 | -3.8494 | 6.2332E-03 | -1.8864E-01 | 3.6405E-01 | -7.631E-01 | 4.9351E-01 |
| 7 | -1.6701 | -2.4884E-01 | 7.6513E-02 | 4.656E-01 | -7.0168E-01 | 3.0604E-01 |
| 8 | -2.4872 | -7.7184E-01 | 1.7599E+00 | -1.934E+00 | 1.18E+00 | -2.913E-01 |
| 9 | -98.926 | -1.0121E-01 | 1.5697E-01 | -1.3331E-01 | 5.9745E-02 | -1.1085E-02 |
| 10 | -6.9888 | 2.194E-02 | 4.5041E-02 | -4.8926E-02 | 2.0185E-02 | -3.6557E-03 |
| 11 | -0.77728 | 1.2315E-01 | 8.0274E-02 | -6.5354E-02 | 1.5408E-02 | -1.3339E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.41 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.02 | mm | 0.00816 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
