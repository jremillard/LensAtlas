# Zoom lens, 19 elements, 18.539 to 291.029 mm, f/3.61 to 5.79

- lens: US9523843B2/table-12
- source: US9523843B2
- example: Table 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.539 to 291.029
- f_number: 3.61 to 5.79
- half_field_deg: 39.01 to 2.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 19 elements and 3 aspheric surfaces. The focal length is 18.539 to
291.029 mm at f/3.61 to 5.79, with a half field of 39.01 to 2.74 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d28 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 18.53928 | 3.60631 | 39.00856 | 2.1 | 33.5031 | 7.54546 | 39.000684 |
| 2 | 105.00169 | 5.7613 | 7.4851 | 46.65937 | 10.98454 | 1.93303 | 91.119657 |
| 3 | 291.02949 | 5.78825 | 2.73699 | 67.33267 | 2 | 1.5 | 105.346624 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.94447 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 66.54596 | 7.85 | 1.49782 / 82.52 | element 2 |
| 3 | -596.23069 | 0.1 | air |  |
| 4 | 67.44029 | 5.4 | 1.59319 / 67.87 | element 3 |
| 5 | 436.18989 | d5 | air |  |
| 6 | 135.29609 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 107.25966 | 1 | 1.804 / 46.58 | element 5 |
| 8 | 15.26261 | 6.7 | air |  |
| 9 | -34.54986 | 1 | 1.834807 / 42.72 | element 6 |
| 10 | 51.89897 | 0.1 | air |  |
| 11 | 34.0967 | 4.5 | 1.784723 / 25.68 | element 7 |
| 12 | -32.12451 | 0.9 | air |  |
| 13 | -21.11569 | 1 | 1.882997 / 40.76 | element 8 |
| 14 | -2390.2062 | 2.1 | 1.92286 / 20.5 | element 9 |
| 15 | -67.61249 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 31.61335 | 3.65 | 1.59319 / 67.87 | element 10 |
| 18 | -218.55454 | 0.1 | air |  |
| 19 | 49.13044 | 3.2 | 1.48749 / 70.41 | element 11 |
| 20 | -63.62105 | 0.1 | air |  |
| 21 | 35.35729 | 4.25 | 1.48749 / 70.41 | element 12 |
| 22 | -34.07826 | 1 | 1.84666 / 23.78 | element 13 |
| 23 | 659.96058 | 3.9 | air |  |
| 24 | -35.03665 | 1 | 1.756998 / 47.82 | element 14, asphere |
| 25 | 17.58221 | 3.9 | 1.698947 / 30.13 | element 15 |
| 26 | -95.26227 | 3.35 | air |  |
| 27 | -55.52002 | 1 | 1.882997 / 40.76 | element 16 |
| 28 | -585.51718 | d28 | air |  |
| 29 | 439.79346 | 2.2 | 1.58913 / 61.16 | element 17, asphere |
| 30 | -53.20688 | 0.1 | air |  |
| 31 | 65.13402 | 1 | 1.834 / 37.16 | element 18 |
| 32 | 27.72956 | 4.1 | 1.48749 / 70.41 | element 19 |
| 33 | -58.13289 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3.335 | 9.4563E-06 | -1.5147E-08 | -1.1686E-12 | 1.6579E-13 |
| 24 | -1.3009 | 6.2381E-06 | 8.9682E-09 | 0 | 0 |
| 29 | -21 | -1.9296E-05 | 5.962E-09 | -1.656E-10 | 4.181E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53928 | mm | 0.0742 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.00067 | mm | 0.156 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.00856 deg, position 1 | 14.2 | mm | 0.284 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 105.00169 | mm | 0.42 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 91.11965 | mm | 0.364 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 291.02949 | mm | 1.16 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 105.34665 | mm | 0.421 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
