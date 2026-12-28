# Zoom lens, 16 elements, 4.43 to 310.1 mm, f/2.52 to 5.63

- lens: US10816781B2/table-5
- source: US10816781B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 310.1
- f_number: 2.52 to 5.63
- half_field_deg: 43.39 to 0.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 16 elements and 3 aspheric surfaces. The focal length is 4.43
to 310.1 mm at f/2.52 to 5.63, with a half field of 43.39 to 0.73 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d7 | d15 | d23 | d26 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.51999 | 43.39058 | 0.75 | 47.5274 | 2.92278 | 5 | 5.25664 | 0.398742 |
| 2 | 37.064 | 5.81666 | 6.11341 | 30.71122 | 8.76826 | 35.9087 | 8 | 2.71478 | 0.395142 |
| 3 | 310.1 | 5.6272 | 0.72895 | 94.88378 | 1.87939 | 20.00918 | 18.01274 | 0.3 | 0.431937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 332.6865 | 2.3 | 1.788 / 47.35 | element 1 |
| 2 | 68.7077 | 7.9529 | 1.437 / 95.1 | element 2 |
| 3 | -792.4624 | 0.1 | air |  |
| 4 | 75.9597 | 6.6 | 1.4978 / 82.57 | element 3 |
| 5 | 1080.6696 | 0.1 | air |  |
| 6 | 95.1129 | 5.2 | 1.4978 / 82.57 | element 4 |
| 7 | 572.0061 | d7 | air |  |
| 8 | 52.5449 | 1 | 1.8348 / 42.73 | element 5 |
| 9 | 11.4702 | 5.7 | air |  |
| 10 | -19.4639 | 0.8 | 1.816 / 46.59 | element 6 |
| 11 | -138.4066 | 0.1 | air |  |
| 12 | 25.9493 | 2.6314 | 1.9459 / 17.98 | element 7 |
| 13 | -143.3398 | 1.5 | air |  |
| 14 | -21.1331 | 0.7 | 1.713 / 53.94 | element 8 |
| 15 | 85.8491 | d15 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | 9.3923 | 3.0788 | 1.5533 / 71.68 | element 9, asphere |
| 18 | -154.0447 | 2.1252 | air | asphere |
| 19 | 20.7239 | 1 | 1.9108 / 35.25 | element 10 |
| 20 | 8.2675 | 2 | air |  |
| 21 | 10.2754 | 0.5 | 1.7859 / 44.17 | element 11 |
| 22 | 7.9325 | 4 | 1.4875 / 70.32 | element 12 |
| 23 | -26.6811 | d23 | air |  |
| 24 | 44.3901 | 2.2259 | 1.5317 / 48.78 | element 13 |
| 25 | -233.6852 | 0.5 | 1.4978 / 82.57 | element 14 |
| 26 | 12.9802 | d26 | air |  |
| 27 | 17.9809 | 2.2407 | 1.5891 / 61.15 | element 15, asphere |
| 28 | -20 | 0.5 | 1.7174 / 29.57 | element 16 |
| 29 | -147.4991 | d29 | air |  |
| 30 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.85 | air |  |
| 32 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.1647 | -4.6313E-05 | -3.6242E-07 | 2.9634E-09 | 0 |
| 18 | 0 | 6.7198E-05 | -4.0471E-07 | 1.0833E-08 | -6.1745E-11 |
| 27 | -1.5478 | 2.257E-05 | -1.3489E-06 | 4.5185E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 37.064 | mm | 0.148 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 310.1 | mm | 1.24 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
