# Zoom lens, 6 elements, 5.211 to 19.202 mm, f/3.18 to 6.76

- lens: US8885265B2/embodiment-7
- source: US8885265B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.211 to 19.202
- f_number: 3.18 to 6.76
- half_field_deg: 37.32 to 11.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.211 to 19.202 mm at f/3.18 to 6.76,
with a half field of 37.32 to 11.57 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2112 | 3.17642 | 37.3205 | 11.4626 | 3.7446 | 2.9547 | 0.430969 |
| 2 | 10.0775 | 4.48115 | 21.4964 | 4.4527 | 8.6675 | 2.4783 | 0.41095 |
| 3 | 19.2022 | 6.76175 | 11.5655 | 0.5 | 16.4628 | 3.1365 | 0.321145 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.2234 | 0.4 | 1.72916 / 54.7 | element 1 |
| 2 | 4.9997 | 1.553 | air |  |
| 3 | 7.9986 | 1.2951 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 15.2149 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.4788 | 1.6045 | 1.72916 / 54.7 | element 3 |
| 7 | -6.6404 | 0.6138 | 1.62004 / 36.3 | element 4 |
| 8 | 24.5194 | 0.3624 | air |  |
| 9 | 7.1781 | 0.9809 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.6628 | d10 | air |  |
| 11 | 44.9132 | 1.5684 | 1.5431 / 56 | element 6, asphere |
| 12 | -14.1508 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.76884E-04 | 1.84567E-05 | -1.28366E-05 | 2.13253E-06 | -1.75595E-07 | 7.54326E-09 | -1.30608E-10 |
| 4 | 0 | -7.21627E-04 | -4.18052E-05 | 2.30883E-06 | -6.83542E-08 | 1.30107E-09 | 0 | 0 |
| 9 | 0 | -3.78053E-03 | 9.2373E-05 | -1.6237E-04 | 2.39315E-05 | -2.65327E-07 | 0 | 0 |
| 11 | 0 | -4.76246E-05 | -1.04771E-04 | 1.43373E-05 | -7.16892E-07 | 1.20619E-08 | 0 | 0 |
| 12 | 0 | 3.43749E-04 | -1.90347E-04 | 2.20451E-05 | -1.02586E-06 | 1.66745E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2112 | mm | 0.0208 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.43097 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3205 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 10.0775 | mm | 0.0403 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.41095 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 19.2022 | mm | 0.0768 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.32113 | mm | 0.0096 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
