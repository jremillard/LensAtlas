# Zoom lens, 12 elements, 4.65 to 64.999 mm, f/3.58 to 6.28

- lens: US8542446B2/embodiment-5
- source: US8542446B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 64.999
- f_number: 3.58 to 6.28
- half_field_deg: 40.73 to 3.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.65 to 64.999 mm at f/3.58 to 6.28,
with a half field of 40.73 to 3.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.58003 | 40.7265 | 0.305 | 19.0154 | 5.3359 | 3.0445 | 0.904619 |
| 2 | 17.4002 | 5.47052 | 12.6564 | 13.1596 | 5.8493 | 5.8777 | 9.5789 | 0.890414 |
| 3 | 64.9995 | 6.27507 | 3.368 | 25.0706 | 1.3032 | 14.8307 | 4.2257 | 0.840267 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.8276 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 28.213 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 28.213 | 3.277 | 1.497 / 81.6 | element 3 |
| 4 | -1107.8748 | 0.15 | air |  |
| 5 | 25.2966 | 2.383 | 1.72916 / 54.7 | element 4 |
| 6 | 77.8517 | d6 | air |  |
| 7 | 64.5421 | 0.3 | 1.883 / 40.8 | element 5 |
| 8 | 5.7281 | 2.9078 | air |  |
| 9 | -28.8918 | 0.3 | 1.7859 / 43.9 | element 6 |
| 10 | 16.4955 | 0.4155 | air |  |
| 11 | 11.4171 | 1.415 | 1.94595 / 18 | element 7 |
| 12 | 54.3402 | d12 | air |  |
| 13 | 6.0373 | 3.3296 | 1.497 / 81.6 | element 8 |
| 14 | -48.6335 | 0.9326 | air |  |
| 15 | 12.1769 | 3.2418 | 1.8047 / 41 | element 9, asphere |
| 16 | -40.5576 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -40.5576 | 0.4 | 1.84666 / 23.8 | element 11 |
| 18 | 7.3379 | 0.3 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 10.7096 | 1.7945 | 1.525 / 70.3 | element 12, asphere |
| 21 | 682.8765 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -7.18404E-04 | -2.38605E-05 | -8.2273E-07 | 0 |
| 20 | 0 | -1.44429E-04 | 3.93254E-06 | 3.07661E-07 | -1.38658E-08 |
| 21 | 0 | -1.01717E-04 | 2.1363E-06 | 4.46802E-07 | -1.80129E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9048 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.7265 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 17.4002 | mm | 0.0696 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.89076 | mm | 0.0087 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6564 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 64.9995 | mm | 0.26 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.84139 | mm | 0.0325 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.368 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
