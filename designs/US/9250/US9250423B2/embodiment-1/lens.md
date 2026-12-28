# Zoom lens, 12 elements, 45.4 to 144.001 mm, f/4.16 to 5.72

- lens: US9250423B2/embodiment-1
- source: US9250423B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.4 to 144.001
- f_number: 4.16 to 5.72
- half_field_deg: 13.46 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.4 to 144.001 mm at f/4.16 to 5.72, with a half field of 13.46 to
4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.4003 | 4.16055 | 13.4581 | 6.2201 | 17.425 | 1.5276 | 17.847 | 0.45 |
| 2 | 80.8558 | 5.26971 | 7.5469 | 20.5205 | 7.4271 | 4.2263 | 17.6411 | 7.955 |
| 3 | 144.0007 | 5.72474 | 4.2736 | 43.6127 | 0.7122 | 1.7229 | 22.1275 | 12.6869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.919 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 33.6128 | 4.2328 | 1.5168 / 64.2 | element 2 |
| 3 | -270.564 | d3 | air |  |
| 4 | -154.1576 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.1505 | 2.2324 | 1.94595 / 18 | element 4 |
| 6 | 51.4756 | 1.1405 | air |  |
| 7 | -56.4347 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 75.9887 | d8 | air |  |
| 9 | 20.7439 | 3.033 | 1.80998 / 40.9 | element 6 |
| 10 | -112.6495 | 0.2922 | air | asphere |
| 11 | 13.9339 | 3.5211 | 1.72916 / 54.7 | element 7 |
| 12 | -141.736 | 1.4681 | 2.001 / 29.1 | element 8 |
| 13 | 11.2002 | 3.6644 | air |  |
| 14 | infinity | 2.6027 | air | stop |
| 15 | 22.1882 | 1.9246 | 1.5176 / 63.5 | element 9 |
| 16 | -80.7684 | d16 | air | asphere |
| 17 | 40.2524 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.314 | d18 | air |  |
| 19 | -23.0443 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -50.2035 | d20 | air |  |
| 21 | -64.6127 | 2.1372 | 1.84666 / 23.8 | element 12 |
| 22 | -27.9667 | 18.3811 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.26572E-05 | 6.4475E-10 | -3.30806E-10 | 2.05826E-12 |
| 16 | 0 | 1.34361E-05 | -2.3166E-07 | 8.10613E-09 | -9.04381E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.4003 | mm | 0.182 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4581 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 80.8558 | mm | 0.323 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5469 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 144.0007 | mm | 0.576 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2736 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
