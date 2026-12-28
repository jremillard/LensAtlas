# Zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.91 to 6.08

- lens: US9019622B2/example-1
- source: US9019622B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.407 to 176.3
- f_number: 2.91 to 6.08
- half_field_deg: 44.16 to 1.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 4.407 to
176.3 mm at f/2.91 to 6.08, with a half field of 44.16 to 1.29 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4075 | 2.90944 | 44.164 | 0.90008 | 34.0504 | 7.45633 | 5.72394 | 0.52972 |
| 2 | 15.7 | 3.97722 | 14.39427 | 21.69449 | 12.025 | 7.9162 | 15.19647 | 0.528578 |
| 3 | 47.60001 | 4.78754 | 4.83335 | 43.46347 | 5.16835 | 6.0854 | 23.65638 | 0.527087 |
| 4 | 176.30006 | 6.08031 | 1.29114 | 57.97994 | 1.84997 | 34.64074 | 3.03952 | 0.527383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.9288 | 1.8 | 1.91082 / 35.25 | element 1 |
| 2 | 47.9825 | 6 | 1.437 / 95 | element 2 |
| 3 | -221.3615 | 0.2 | air |  |
| 4 | 42.5678 | 3.8 | 1.49782 / 82.57 | element 3 |
| 5 | 176.2978 | d5 | air |  |
| 6 | 281.2471 | 1.1 | 1.90265 / 35.73 | element 4 |
| 7 | 8.5375 | 4.35 | air |  |
| 8 | -47.3993 | 0.9 | 1.788 / 47.35 | element 5 |
| 9 | 22.7834 | 0.2 | air |  |
| 10 | 14.2653 | 4.6 | 1.80518 / 25.45 | element 6 |
| 11 | -19.6976 | 0.6 | air |  |
| 12 | -15.7768 | 0.8 | 1.7725 / 49.62 | element 7 |
| 13 | 87.9533 | d13 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 10.0167 | 2.4 | 1.59201 / 67.05 | element 8, asphere |
| 16 | -52.0434 | 0.2 | air | asphere |
| 17 | 8.6454 | 2.4 | 1.49782 / 82.57 | element 9 |
| 18 | 82.1508 | 1 | 1.834 / 37.18 | element 10 |
| 19 | 6.7178 | 1.1 | air |  |
| 20 | 113.4489 | 1.5 | 1.49782 / 82.57 | element 11 |
| 21 | -25.2898 | d21 | air |  |
| 22 | 16.3759 | 1.8 | 1.58913 / 61.22 | element 12 |
| 23 | -182.2597 | 0.8 | 1.80518 / 25.45 | element 13 |
| 24 | 65.6111 | d24 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.39 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -0.8371 | 3.31498E-05 | -1.97146E-06 | 0 |
| 16 | 0 | 5.40906E-05 | -2.86274E-06 | 1.60868E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4075 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.164 deg, position 1 | 7 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.7 | mm | 0.0628 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.00785 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.39427 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 47.60001 | mm | 0.19 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.83335 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 176.30006 | mm | 0.705 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52999 | mm | 0.0882 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.29114 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.4998): printed Y (7.0, 7.8) is the full image diagonal;
  half is 3.5 / 3.9.
- **Doubtful values** `ih_2` (calculated 4.04961), `ih_3` (calculated 4.04946): the printed height
  may be that of the image sensor, or a rounded field angle.
- **Doubtful value** `ih_4` (calculated 4.04978): the printed height is that without distortion.
