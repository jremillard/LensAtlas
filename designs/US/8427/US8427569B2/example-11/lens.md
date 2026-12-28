# Miniature camera lens, 5 elements, 4.66 mm, f/2.88

- lens: US8427569B2/example-11
- source: US8427569B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.66
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.66 mm at f/2.88.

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
| 1 | 2.163 | 0.7 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -12.492 | 0.02 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 4.601 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.825 | 0.43 | air | asphere |
| 6 | -12.506 | 0.72 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -2.735 | 0.67 | air | asphere |
| 8 | -1.668 | 0.66 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.09 | 0.56 | air | asphere |
| 10 | -3.894 | 0.45 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.247 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.374489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.14354 | -1.4937E-03 | -5.1668E-04 | -3.069E-03 | 1.9585E-03 | 2.3605E-03 | -3.6969E-03 |
| 2 | -2.7713 | 2.3422E-02 | -6.6611E-03 | -1.2764E-03 | -2.2454E-03 | -1.7472E-02 | 3.0397E-03 |
| 4 | -3.301 | -5.2646E-02 | 6.1218E-02 | -3.6958E-02 | -2.8962E-02 | -1.9938E-02 | 3.7629E-02 |
| 5 | -5.5216 | 2.496E-02 | 3.7355E-02 | -1.1583E-02 | -2.1095E-02 | -5.9217E-03 | 1.8585E-02 |
| 6 | -30 | -3.0159E-02 | 1.4241E-03 | 2.1189E-02 | 4.6808E-03 | 2.3785E-03 | -3.1313E-03 |
| 7 | 1.1492 | -1.5511E-02 | 1.4712E-03 | 3.409E-04 | 1.8102E-03 | 3.573E-04 | 7.4345E-04 |
| 8 | -0.025289 | -2.0414E-02 | 2.1106E-02 | 3.0398E-03 | -2.0563E-03 | 3.3434E-04 | 1.4615E-04 |
| 9 | -2.5566 | -7.6664E-02 | 2.6939E-02 | -1.7333E-03 | 9.4557E-05 | -3.6312E-05 | -3.2167E-06 |
| 10 | -30 | -4.0555E-02 | 6.9364E-03 | -8.5151E-05 | -1.2705E-04 | 2.248E-05 | -1.3347E-06 |
| 11 | -12.319 | -3.1415E-02 | 4.5904E-03 | -7.2751E-04 | 8.2796E-05 | -6.1047E-06 | 2.1809E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.66 | mm | 0.0186 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 3.508 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
