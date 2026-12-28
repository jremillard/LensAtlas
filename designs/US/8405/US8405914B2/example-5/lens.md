# Zoom lens, 11 elements, 6.87 to 19.57 mm, f/4.04 to 5.63

- lens: US8405914B2/example-5
- source: US8405914B2
- example: Example 5, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.87 to 19.57
- f_number: 4.04 to 5.63
- half_field_deg: 30.6 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 8 aspheric surfaces. The focal length is 6.87 to 19.57 mm at f/4.04 to 5.63,
with a half field of 30.6 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.87 | 4.04 | 30.6 | 0.45 | 5.769 | 5.035 | 2.523 | 3.526 | 0.604041 |
| 2 | 11.5 | 4.77 | 19.4 | 2.909 | 3.31 | 2.84 | 2.878 | 5.365 | 0.593024 |
| 3 | 19.57 | 5.63 | 11.7 | 5.012 | 1.207 | 0.5 | 3.161 | 7.423 | 0.6116 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.201 | 0.6 | 1.90681 / 21.2 | element 1 |
| 2 | 23.245 | 0.84 | air |  |
| 3 | infinity | 7.24 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.736 | 2.31 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -22.156 | d6 | air | asphere |
| 7 | -44.307 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 7.549 | 1.28 | air |  |
| 9 | -12.799 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 8.085 | 1.23 | 1.90681 / 21.2 | element 5 |
| 11 | -937 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 11.203 | 0.92 | 1.80892 / 40.5 | element 6, asphere |
| 14 | 31.415 | d14 | air |  |
| 15 | 7.081 | 1.23 | 1.58313 / 59.4 | element 7, asphere |
| 16 | 119.136 | 1.16 | air |  |
| 17 | 11.573 | 0.5 | 1.90366 / 31.3 | element 8 |
| 18 | 4.374 | 1.88 | 1.497 / 81.6 | element 9 |
| 19 | -15.916 | d19 | air |  |
| 20 | 8.383 | 0.9 | 1.607 / 27 | element 10, asphere |
| 21 | 4.642 | d21 | air | asphere |
| 22 | 9.112 | 1.59 | 1.53048 / 55.7 | element 11, asphere |
| 23 | 10.062 | 2.84 | air | asphere |
| 24 | infinity | 0.85 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.00612E-04 | -5.65833E-06 | 6.71358E-07 | -3.13811E-08 | 5.28309E-10 |
| 6 | 0 | 3.10282E-05 | -6.37579E-06 | 9.60967E-07 | -5.17969E-08 | 9.91337E-10 |
| 13 | 0 | -1.16542E-04 | -5.86821E-06 | 1.27237E-06 | -1.54113E-07 | 0 |
| 15 | 0 | -3.29922E-04 | 7.12583E-06 | -1.35164E-06 | 1.33919E-07 | 0 |
| 20 | 0 | -3.005E-04 | 2.34037E-05 | -1.45128E-05 | 1.92611E-06 | 0 |
| 21 | 0 | -3.41301E-04 | 6.74802E-05 | -3.29495E-05 | 3.53626E-06 | 0 |
| 22 | 0 | -3.23229E-03 | 3.54187E-04 | -3.02748E-05 | 1.57904E-06 | -3.82727E-08 |
| 23 | 0 | -5.88641E-03 | 5.07681E-04 | -4.02984E-05 | 1.96042E-06 | -4.3783E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.87 | mm | 0.0275 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.6 deg, position 1 | 3.42 | mm | 0.0684 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 19.57 | mm | 0.0783 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
