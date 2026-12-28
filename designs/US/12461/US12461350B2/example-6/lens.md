# Zoom lens, 12 elements, 14.42 to 29.1 mm, f/4.11 to 4.1

- lens: US12461350B2/example-6
- source: US12461350B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 29.1
- f_number: 4.11 to 4.1
- half_field_deg: 57.89 to 34.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 12 elements and 4 aspheric surfaces. The focal length
is 14.42 to 29.1 mm at f/4.11 to 4.1, with a half field of 57.89 to 34.04 degrees. The table gives 3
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 4.112 | 57.894 | 32.7 | 3.3 | 2 | 8.629 | 14.999489 |
| 2 | 20 | 4.109 | 45.8395 | 15.803 | 3.278 | 2.984 | 4.993 | 23.316874 |
| 3 | 29.1 | 4.103 | 34.0425 | 1.5 | 3.381 | 4.722 | 3.918 | 30.781899 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.9442 | 3 | 1.6937 / 53.32 | element 1 |
| 2 | 15.8849 | 5.141 | air | asphere |
| 3 | 30.8741 | 2.9 | 1.6937 / 53.32 | element 2 |
| 4 | 22.7553 | 12.325 | air | asphere |
| 5 | -38.9239 | 1.9 | 1.49782 / 82.57 | element 3 |
| 6 | 42.3247 | 0.1 | air |  |
| 7 | 48.8462 | 6.06 | 1.67133 / 40.29 | element 4 |
| 8 | -65.3473 | d8 | air |  |
| 9 | 20.482 | 4.147 | 1.63054 / 58.44 | element 5 |
| 10 | 153.843 | 2.64 | air |  |
| 11 | 18.2921 | 1.2 | 1.883 / 40.66 | element 6 |
| 12 | 9.0271 | 4.552 | 1.52806 / 60.56 | element 7 |
| 13 | 142.1126 | 2.5 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -566.9709 | 1.1 | 1.816 / 46.59 | element 8 |
| 16 | 15.5095 | 3.515 | 1.49782 / 82.57 | element 9 |
| 17 | -499.1588 | 0.815 | air | asphere |
| 18 | 32.5606 | 6.07 | 1.49782 / 82.57 | element 10 |
| 19 | -13.3024 | d19 | air |  |
| 20 | -20.219 | 1 | 1.55016 / 63.07 | element 11 |
| 21 | 49.7171 | d21 | air |  |
| 22 | -64.4158 | 1.2 | 1.5168 / 63.88 | element 12 |
| 23 | -54.8198 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.53E-08 | 2.82E-08 | -1.17E-10 | 1.3E-13 | 0 |
| 4 | -1 | 2.73E-05 | -2.5E-08 | 4.4E-10 | -1.16E-12 | 2.22E-15 |
| 17 | 0 | 5.55E-05 | 1.14E-07 | 2.67E-09 | -2.49E-11 | 0 |
| 23 | 0 | 3.06E-05 | 2.73E-08 | -4.72E-11 | 7.08E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15 | mm | 0.06 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.894 deg, position 1 | 20.5 | mm | 0.41 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.317 | mm | 0.0933 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.8395 deg, position 2 | 20.5 | mm | 0.41 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.785 | mm | 0.123 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 34.0425 deg, position 3 | 20.5 | mm | 0.41 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
