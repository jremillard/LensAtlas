# Zoom lens, 13 elements, 4.407 to 176.305 mm, f/2.93 to 5.98

- lens: US9019622B2/example-3
- source: US9019622B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.407 to 176.305
- f_number: 2.93 to 5.98
- half_field_deg: 44.15 to 1.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 13 elements and 2 aspheric surfaces. The focal length is 4.407 to
176.305 mm at f/2.93 to 5.98, with a half field of 44.15 to 1.29 degrees. The table gives 4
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4075 | 2.93426 | 44.15413 | 0.89998 | 34.127 | 7.83663 | 4.72518 | 0.530155 |
| 2 | 15.7 | 4.03058 | 14.4003 | 21.63034 | 12.24012 | 8.06163 | 14.39121 | 0.530265 |
| 3 | 47.60001 | 4.87426 | 4.83385 | 43.30567 | 5.46236 | 6.24145 | 22.925 | 0.530352 |
| 4 | 176.30548 | 5.98056 | 1.29094 | 57.97751 | 1.85 | 32.61629 | 3.04552 | 0.530429 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.3753 | 1.8 | 1.91082 / 35.25 | element 1 |
| 2 | 47.975 | 6 | 1.437 / 95 | element 2 |
| 3 | -218.0715 | 0.2 | air |  |
| 4 | 42.9114 | 3.8 | 1.49782 / 82.57 | element 3 |
| 5 | 177.493 | d5 | air |  |
| 6 | 315.0519 | 1.1 | 1.90265 / 35.73 | element 4 |
| 7 | 8.6946 | 4.4 | air |  |
| 8 | -31.8602 | 0.9 | 1.788 / 47.35 | element 5 |
| 9 | 31.3673 | 0.2 | air |  |
| 10 | 15.7719 | 4.6 | 1.80518 / 25.45 | element 6 |
| 11 | -17.5294 | 0.6 | air |  |
| 12 | -14.3291 | 0.8 | 1.7725 / 49.62 | element 7 |
| 13 | 107.8052 | d13 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 9.158 | 2.4 | 1.59201 / 67.05 | element 8, asphere |
| 16 | -37.0828 | 0.2 | air | asphere |
| 17 | 11.0772 | 2.4 | 1.49782 / 82.57 | element 9 |
| 18 | -134.8964 | 1.5 | 1.834 / 37.18 | element 10 |
| 19 | 7.037 | 1 | air |  |
| 20 | 67.8174 | 1.5 | 1.49782 / 82.57 | element 11 |
| 21 | -26.8569 | d21 | air |  |
| 22 | 15.2863 | 1.8 | 1.59319 / 67.9 | element 12 |
| 23 | -297.4796 | 0.8 | 1.6727 / 32.19 | element 13 |
| 24 | 41.2256 | d24 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.39 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -0.9448 | 3.82466E-05 | 0 |
| 16 | 0 | 6.09831E-05 | -3.71841E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4075 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.15413 deg, position 1 | 7 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.7 | mm | 0.0628 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.00785 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.4003 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 47.60001 | mm | 0.19 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.83385 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 176.30548 | mm | 0.705 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52997 | mm | 0.0882 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.29094 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.50004): printed Y (7.0, 7.8) is the full image diagonal;
  half is 3.5 / 3.9.
- **Doubtful values** `ih_2` (calculated 4.05004), `ih_3` (calculated 4.05004): the printed height
  may be that of the image sensor, or a rounded field angle.
- **Doubtful value** `ih_4` (calculated 4.05002): the printed height is that without distortion.
