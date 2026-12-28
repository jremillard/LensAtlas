# Zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.9 to 6.04

- lens: US9019622B2/example-2
- source: US9019622B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.407 to 176.3
- f_number: 2.9 to 6.04
- half_field_deg: 44.16 to 1.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 4.407 to
176.3 mm at f/2.9 to 6.04, with a half field of 44.16 to 1.29 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4075 | 2.89643 | 44.15746 | 0.90012 | 34.0504 | 7.19867 | 5.72495 | 0.530021 |
| 2 | 15.7 | 3.94568 | 14.3991 | 21.69453 | 12.025 | 7.65855 | 15.19748 | 0.530065 |
| 3 | 47.60001 | 4.74158 | 4.83198 | 43.46351 | 5.16835 | 5.82774 | 23.65739 | 0.530134 |
| 4 | 176.30006 | 6.03502 | 1.29095 | 57.97998 | 1.84997 | 34.38309 | 3.04053 | 0.53087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.7491 | 1.8 | 1.91082 / 35.25 | element 1 |
| 2 | 47.1251 | 6 | 1.437 / 95 | element 2 |
| 3 | -279.6405 | 0.2 | air |  |
| 4 | 43.6242 | 3.8 | 1.49782 / 82.57 | element 3 |
| 5 | 204.4046 | d5 | air |  |
| 6 | 206.9524 | 1.1 | 1.90265 / 35.73 | element 4 |
| 7 | 8.1853 | 4.5 | air |  |
| 8 | -42.0468 | 0.9 | 1.788 / 47.35 | element 5 |
| 9 | 44.8258 | 0.2 | air |  |
| 10 | 14.8008 | 4.6 | 1.80518 / 25.45 | element 6 |
| 11 | -13.4995 | 1 | 1.883 / 40.66 | element 7 |
| 12 | 42.6389 | d12 | air |  |
| 13 | infinity | 0.75 | air | stop |
| 14 | 10.5856 | 2.3 | 1.59201 / 67.05 | element 8, asphere |
| 15 | -31.9516 | 0.2 | air | asphere |
| 16 | 8.3719 | 2.4 | 1.49782 / 82.57 | element 9 |
| 17 | 366.3843 | 1 | 1.834 / 37.18 | element 10 |
| 18 | 6.8715 | 1.4 | air |  |
| 19 | -22.1431 | 1.5 | 1.49782 / 82.57 | element 11 |
| 20 | -12.8809 | d20 | air |  |
| 21 | 16.4211 | 1.8 | 1.58913 / 61.22 | element 12 |
| 22 | -247.3838 | 0.8 | 1.80518 / 25.45 | element 13 |
| 23 | 64.4981 | d23 | air |  |
| 24 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.39 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -0.7992 | 2.04962E-05 | 0 |
| 15 | 0 | 8.40989E-05 | -3.91763E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4075 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.15746 deg, position 1 | 7 | mm | 0.14 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.7 | mm | 0.0628 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.00785 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.3991 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 47.60001 | mm | 0.19 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0238 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.83198 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 176.30006 | mm | 0.705 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52999 | mm | 0.0882 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.29095 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.50001): printed Y (7.0, 7.8) is the full image diagonal;
  half is 3.5 / 3.9.
- **Doubtful values** `ih_2` (calculated 4.05001), `ih_3` (calculated 4.05): the printed height may
  be that of the image sensor, or a rounded field angle.
- **Doubtful value** `ih_4` (calculated 4.04996): the printed height is that without distortion.
