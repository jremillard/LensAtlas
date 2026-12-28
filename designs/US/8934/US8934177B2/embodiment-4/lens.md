# Zoom lens, 14 elements, 46.351 to 169.75 mm, f/4.12 to 5.77

- lens: US8934177B2/embodiment-4
- source: US8934177B2
- example: Embodiment 4, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.351 to 169.75
- f_number: 4.12 to 5.77
- half_field_deg: 13.27 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 14 elements and 3 aspheric surfaces. The
focal length is 46.351 to 169.75 mm at f/4.12 to 5.77, with a half field of 13.27 to 3.57 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 46.3507 | 4.12019 | 13.2727 | 1.2086 | 27.834 | 3.1788 | 21.5762 | 1.5 | 16.151554 |
| 2 | 88.6931 | 4.94424 | 6.8467 | 15.3858 | 13.6569 | 5.5141 | 15.5785 | 5.1624 | 16.151148 |
| 3 | 169.7505 | 5.7683 | 3.5708 | 27.7816 | 1.2611 | 2.6 | 12.5326 | 11.1224 | 16.148404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.1279 | 4.0001 | 1.48749 / 70.4 | element 1 |
| 2 | -523.9082 | 0.15 | air |  |
| 3 | 37.8671 | 1 | 1.85026 / 32.3 | element 2 |
| 4 | 25.6949 | 4.9628 | 1.497 / 81.6 | element 3 |
| 5 | 135.25 | d5 | air |  |
| 6 | 542.8284 | 0.8 | 1.8061 / 33.3 | element 4 |
| 7 | 13.9576 | 2.675 | 1.94595 / 18 | element 5 |
| 8 | 25.7371 | 1.7696 | air |  |
| 9 | -48.0601 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 78.4353 | d10 | air |  |
| 11 | 20.9051 | 4.6826 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -103.5247 | 3.8806 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 876.5738 | 0.8 | 1.90366 / 31.3 | element 8 |
| 15 | 15.9212 | 3.8299 | 1.48749 / 70.4 | element 9 |
| 16 | -204.4819 | 1.6 | air |  |
| 17 | 21.0282 | 5 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -20.6747 | 0.7 | 1.76182 / 26.6 | element 11 |
| 19 | -33.14 | d19 | air |  |
| 20 | 71.1316 | 0.7 | 1.7725 / 49.6 | element 12 |
| 21 | 13.9464 | d21 | air |  |
| 22 | -29.3855 | 0.8 | 1.8042 / 46.5 | element 13 |
| 23 | 270.348 | d23 | air |  |
| 24 | 58.1797 | 5 | 1.84666 / 23.8 | element 14 |
| 25 | -50.7763 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -7.53929E-06 | 2.34563E-09 | -1.57108E-10 | -2.18254E-12 |
| 12 | 0 | 1.03152E-05 | 1.26993E-08 | -3.99096E-10 | -9.17315E-13 |
| 17 | 0 | -2.15516E-05 | -4.36232E-11 | -1.25723E-09 | 9.25701E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3507 | mm | 0.185 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.15 | mm | 0.0646 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.2727 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 88.6931 | mm | 0.355 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.15 | mm | 0.0646 | printed | TABLE-US-00015 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.8467 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 169.7505 | mm | 0.679 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 16.15 | mm | 0.0849 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.5708 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
