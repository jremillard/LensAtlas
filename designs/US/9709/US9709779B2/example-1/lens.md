# Zoom lens, 19 elements, 10.3 to 97 mm, f/4.08 to 5.83

- lens: US9709779B2/example-1
- source: US9709779B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.08 to 5.83
- half_field_deg: 40.21 to 4.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification". It has 19 elements and 3 aspheric
surfaces. The focal length is 10.3 to 97 mm at f/4.08 to 5.83, with a half field of 40.21 to 4.78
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.08 | 40.21108 | 2.1 | 19.87565 | 4.4906 | 3.02442 | 14.049311 |
| 2 | 50.00021 | 5.79 | 9.16962 | 29.30442 | 4.17251 | 3.80672 | 3.70831 | 32.952651 |
| 3 | 97.00042 | 5.83 | 4.78008 | 39.87067 | 2 | 1.6 | 5.91502 | 34.063803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.9416 | 1.6 | 2.001 / 29.14 | element 1 |
| 2 | 37.462 | 7.65 | 1.49782 / 82.57 | element 2 |
| 3 | -339.5674 | 0.1 | air |  |
| 4 | 41.6639 | 5.55 | 1.883 / 40.66 | element 3 |
| 5 | 520.6025 | d5 | air |  |
| 6 | 2429.7649 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 8.6673 | 5.75 | air |  |
| 8 | -10.8429 | 1 | 1.48749 / 70.31 | element 5 |
| 9 | -45.5363 | 0.85 | air |  |
| 10 | 52.5147 | 3.1 | 1.80809 / 22.74 | element 6 |
| 11 | -17.4657 | 0.3 | air |  |
| 12 | -16.1357 | 1 | 1.954 / 33.46 | element 7 |
| 13 | -39.2793 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 29.3843 | 1 | 1.90265 / 35.73 | element 8 |
| 16 | 14.8567 | 2.8 | 1.71999 / 50.27 | element 9 |
| 17 | -55.559 | d17 | air |  |
| 18 | 13.5564 | 3.35 | 1.49782 / 82.57 | element 10 |
| 19 | -24.9755 | 1 | 1.95 / 29.37 | element 11 |
| 20 | -183.0794 | 2.15 | air |  |
| 21 | -145.2052 | 2.25 | 1.80244 / 25.55 | element 12, asphere |
| 22 | -14.78 | 1 | 1.76684 / 46.78 | element 13 |
| 23 | 23.7425 | 2.8 | air |  |
| 24 | 25.8106 | 3 | 1.5168 / 63.88 | element 14 |
| 25 | -15.0644 | 0.1 | air |  |
| 26 | -568.8377 | 3 | 1.56883 / 56 | element 15 |
| 27 | -9.3137 | 1 | 1.954 / 33.46 | element 16 |
| 28 | 98.3635 | 0.1 | air |  |
| 29 | 15.0059 | 1 | 1.95 / 29.37 | element 17 |
| 30 | 7.0809 | 4.25 | 1.64769 / 33.73 | element 18 |
| 31 | -21.2496 | 1.45 | air |  |
| 32 | -11.4669 | 1 | 1.7433 / 49.32 | element 19 |
| 33 | -29.8012 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -21 | 9.19258E-05 | -6.71049E-07 | 3.76181E-09 | -1.11659E-11 |
| 21 | -14.2727 | 1.25451E-05 | 1.56196E-07 | -2.20815E-09 | 0 |
| 33 | -1.9208 | -8.91367E-05 | -1.72158E-06 | 2.40673E-08 | -6.77013E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.04941 | mm | 0.0562 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.21108 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50.00021 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.95254 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 97.00042 | mm | 0.388 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.06346 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
