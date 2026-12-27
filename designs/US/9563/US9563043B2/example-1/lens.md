# Zoom lens, 13 elements, 6.17 to 41.54 mm, f/2 to 4.1

- lens: US9563043B2/example-1
- source: US9563043B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.17 to 41.54
- f_number: 2 to 4.1
- half_field_deg: 39.7 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 13 elements and 5 aspheric surfaces. The focal length is 6.17
to 41.54 mm at f/2 to 4.1, with a half field of 39.7 to 6.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.17 | 2 | 39.7 | 0.46 | 19.07 | 3.7 | 5.53 | 0.436863 |
| 2 | 16 | 3.1 | 16.4 | 10.95 | 5.98 | 5.51 | 10.09 | 0.485608 |
| 3 | 41.54 | 4.1 | 6.5 | 21.98 | 2.02 | 19.07 | 5.77 | 0.586234 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.0406 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 28.1663 | 3.2 | 1.603 / 65.4 | element 2 |
| 3 | 95.7899 | 0.1 | air |  |
| 4 | 27.917 | 2.8 | 1.59319 / 67.9 | element 3 |
| 5 | 95.781 | d5 | air |  |
| 6 | 48.205 | 1.1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 5.9983 | 5.2 | air | asphere |
| 8 | -18.5 | 0.9 | 1.603 / 65.4 | element 5 |
| 9 | 59.7963 | 0.1 | air |  |
| 10 | 20.4465 | 1.9 | 1.92286 / 20.9 | element 6 |
| 11 | -459.923 | d11 | air |  |
| 12 | infinity | 0.7 | air | stop |
| 13 | 10.1948 | 2.55 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -35.4141 | 0.5 | air | asphere |
| 15 | 9.1807 | 2 | 1.6 / 65.4 | element 8 |
| 16 | 132.3288 | 0.6 | 1.74951 / 35.3 | element 9 |
| 17 | 6.8378 | 1.35 | air |  |
| 18 | -31.9343 | 0.6 | 1.74951 / 35.3 | element 10 |
| 19 | 7.5503 | 2.6 | 1.48749 / 70.3 | element 11 |
| 20 | -10.2389 | d20 | air |  |
| 21 | 13.7079 | 2.1 | 1.49782 / 82.6 | element 12 |
| 22 | 104.3223 | d22 | air |  |
| 23 | -167.65 | 1.2 | 1.53153 / 56 | element 13 |
| 24 | -33.3219 | 0.5 | air | asphere |
| 25 | infinity | 0.5 | 1.5168 / 63.9 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 0.5 | 1.5168 / 63.9 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -7.104E-05 | 2.104E-07 |
| 7 | -0.6559 | 8.035E-05 | 0 |
| 13 | -0.0276 | -7.996E-05 | 0 |
| 14 | 0 | 1.092E-04 | 0 |
| 24 | 0 | 3.729E-04 | -7.079E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.17 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.357 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.357 | mm | 0.008 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.54 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.357 | mm | 0.0208 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 0.436863), `bf_2` (calculated 0.485608), `bf_3` (calculated 0.586234). The patent
  means something else, or the number was misread.
