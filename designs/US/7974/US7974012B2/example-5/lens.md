# Zoom lens, 18 elements, 16.4 to 102 mm, f/3.6 to 5.8

- lens: US7974012B2/example-5
- source: US7974012B2
- example: Example 5, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 102
- f_number: 3.6 to 5.8
- half_field_deg: 42 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 18 elements and 3 aspheric
surfaces. The focal length is 16.4 to 102 mm at f/3.6 to 5.8, with a half field of 42 to 7.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 3.6 | 42 | 1.709 | 18.207 | 2.525 | 4 | 38.199485 |
| 2 | 55 | 5.1 | 13.9 | 26.331 | 4.749 | 5.05 | 1.475 | 62.874129 |
| 3 | 102 | 5.8 | 7.7 | 37.251 | 0.2 | 5.525 | 1 | 78.617375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.8859 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.0964 | 7.087 | 1.630009 / 61.28 | element 2 |
| 3 | 3646.5256 | 0.1 | air |  |
| 4 | 48.8123 | 4.415 | 1.81547 / 46.65 | element 3 |
| 5 | 138.1872 | d5 | air |  |
| 6 | 99.0907 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 69.8084 | 1 | 1.825495 / 44.24 | element 5 |
| 8 | 11.3523 | 6.3636 | air |  |
| 9 | -26.7608 | 1 | 1.834 / 42.6 | element 6 |
| 10 | 37.866 | 0.5309 | air |  |
| 11 | 29.7415 | 5.0776 | 1.848386 / 22.93 | element 7 |
| 12 | -24.9665 | 0.8398 | air |  |
| 13 | -20.4861 | 1.0028 | 1.832305 / 37.93 | element 8 |
| 14 | -62.1035 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 28.8737 | 1.75 | 1.84666 / 23.78 | element 9 |
| 17 | 17.205 | 4.1402 | 1.519 / 59.42 | element 10 |
| 18 | -28.5208 | 0.2 | air |  |
| 19 | 22.7031 | 2.351 | 1.498 / 82.49 | element 11 |
| 20 | 150.0469 | d20 | air |  |
| 21 | -41.4874 | 0.15 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -36.4874 | 1 | 1.834 / 37.16 | element 13 |
| 23 | 15.4285 | 3.0254 | 1.805181 / 25.43 | element 14 |
| 24 | 480.3477 | 4.5 | air |  |
| 25 | -19.6899 | 1 | 1.820865 / 40.29 | element 15 |
| 26 | -51.7953 | d26 | air |  |
| 27 | 39.2092 | 5.9232 | 1.494313 / 69.65 | element 16 |
| 28 | -19.8633 | 0.6672 | air |  |
| 29 | 41.5729 | 7.0735 | 1.48749 / 70.41 | element 17 |
| 30 | -15.2714 | 1.4 | 1.8061 / 40.78 | element 18 |
| 31 | -67.991 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -158.1928 | 4.5259E-05 | -2.0803E-07 | 7.0439E-10 | -1.27E-12 |
| 21 | 8.3216 | 3.1116E-05 | 3.2673E-08 | 0 | 0 |
| 31 | -2.2227 | 1.3853E-05 | 6.33E-09 | -1.4184E-10 | 1.5652E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.199 | mm | 0.153 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.873 | mm | 0.251 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.62 | mm | 0.314 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
