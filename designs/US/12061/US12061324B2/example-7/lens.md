# Zoom lens, 16 elements, 4.397 to 250.201 mm, f/3.35 to 7.17

- lens: US12061324B2/example-7
- source: US12061324B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.397 to 250.201
- f_number: 3.35 to 7.17
- half_field_deg: 43.6 to 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 16 elements and 3 aspheric surfaces. The focal length is
4.397 to 250.201 mm at f/3.35 to 7.17, with a half field of 43.6 to 0.9 degrees. The table gives 3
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d25 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.397 | 3.354 | 43.6 | 0.5 | 43.318 | 1 | 8.806 | 5.59 | 0.600044 |
| 2 | 12.677 | 4.256 | 17.4815 | 18.809 | 19.648 | 4.13 | 8.909 | 10.542 | 0.59914 |
| 3 | 250.201 | 7.172 | 0.899 | 61.777 | 0.833 | 8.17 | 27.759 | 3.684 | 0.598557 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.16059 | 1.8 | 1.8044 / 39.61 | element 1 |
| 2 | 63.31232 | 5.65 | 1.437 / 95.1 | element 2 |
| 3 | -315.75938 | 0.2 | air |  |
| 4 | 75.70769 | 3.5 | 1.49782 / 82.57 | element 3 |
| 5 | 509.5212 | 0.2 | air |  |
| 6 | 54.53234 | 4.1 | 1.49782 / 82.57 | element 4 |
| 7 | 394.77865 | d7 | air |  |
| 8 | 1001.5272 | 1 | 1.788 / 47.35 | element 5 |
| 9 | 8.03857 | 4.5 | air |  |
| 10 | -24.83933 | 0.9 | 1.83481 / 42.73 | element 6 |
| 11 | 53.48225 | 0.2 | air |  |
| 12 | 17.37996 | 3 | 1.92286 / 20.88 | element 7 |
| 13 | -72.51614 | 0.9 | 1.91082 / 35.25 | element 8 |
| 14 | 48.65649 | d14 | air |  |
| 15 | infinity | 0.75 | air | stop |
| 16 | 10.27226 | 2.5 | 1.55332 / 71.68 | element 9, asphere |
| 17 | -59.97135 | 0.2 | air | asphere |
| 18 | 10.93597 | 2.1 | 1.49782 / 82.57 | element 10 |
| 19 | 1249.1187 | 0.8 | 1.883 / 40.66 | element 11 |
| 20 | 8.89183 | 0.65 | air |  |
| 21 | 27.0831 | 1.9 | 1.48749 / 70.32 | element 12 |
| 22 | -18.25921 | d22 | air |  |
| 23 | 73.43106 | 1.2 | 1.79504 / 28.69 | element 13 |
| 24 | -179.22763 | 0.6 | 1.66501 / 53.81 | element 14 |
| 25 | 15.48596 | d25 | air |  |
| 26 | 17.31291 | 3.05 | 1.62299 / 58.12 | element 15, asphere |
| 27 | -12.30844 | 0.8 | 1.834 / 37.18 | element 16 |
| 28 | -65.03803 | d28 | air |  |
| 29 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 30 | infinity | 1.348 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | -0.532 | -1.37799E-06 | -2.97638E-08 |
| 17 | 0 | 7.52375E-05 | -3.72394E-07 |
| 26 | 0 | 2.3597E-05 | 1.60894E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.397 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.6 deg, position 1 | 3.4 | mm | 0.068 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 12.677 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 250.201 | mm | 1 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.125 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
