# Zoom lens, 6 elements, 17.299 to 32.281 mm, f/4.19 to 5.7

- lens: US8576493B2/embodiment-4
- source: US8576493B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.299 to 32.281
- f_number: 4.19 to 5.7
- half_field_deg: 35.01 to 18.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 6 elements and 4 aspheric surfaces. The focal length is 17.299
to 32.281 mm at f/4.19 to 5.7, with a half field of 35.01 to 18.78 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d12 |
|---|---|---|---|---|---|---|
| 1 | 17.2994 | 4.19061 | 35.0103 | 7.6167 | 32.2539 | 28.386509 |
| 2 | 23.6313 | 4.97062 | 25.5484 | 8.006 | 17.5438 | 33.350568 |
| 3 | 32.2811 | 5.69657 | 18.7778 | 8.3638 | 6.5072 | 40.098091 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 16.188 | d2 | air |  |
| 3 | 50.9363 | 2.1 | 1.63193 / 23.4 | element 2, asphere |
| 4 | 864.3776 | d4 | air | asphere |
| 5 | infinity | 1.2 | air | stop |
| 6 | 14.4588 | 0.8 | 1.834 / 37.3 | element 3 |
| 7 | 8.2105 | 3.2419 | 1.72916 / 54.7 | element 4 |
| 8 | 116.8469 | 7.5937 | air |  |
| 9 | -11.9089 | 1.3254 | 1.5436 / 56 | element 5, asphere |
| 10 | -8.7806 | 0.4728 | air |  |
| 11 | -21.5152 | 1 | 1.63193 / 23.4 | element 6 |
| 12 | -71.7714 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.12574E-06 | -1.70307E-07 | 3.24878E-09 | -2.05644E-11 |
| 4 | 0 | -1.57042E-05 | -1.43458E-07 | 2.4373E-09 | -1.74973E-11 |
| 9 | 0 | -2.41672E-04 | -3.68593E-06 | 2.256E-07 | -4.72564E-09 |
| 12 | 0 | -1.00644E-05 | -1.00172E-06 | 1.04753E-07 | -1.63555E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.2994 | mm | 0.0692 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.38654 | mm | 0.114 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.0103 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 23.6313 | mm | 0.0945 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.35061 | mm | 0.133 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.5484 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 32.2811 | mm | 0.129 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.09815 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.7778 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
