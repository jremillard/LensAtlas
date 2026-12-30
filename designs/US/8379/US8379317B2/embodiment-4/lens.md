# Zoom lens, 10 elements, 3.4068 to 17.187 mm, f/2.0626 to 5.59286

- lens: US8379317B2/embodiment-4
- source: US8379317B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4068 to 17.187
- f_number: 2.0626 to 5.59286
- half_field_deg: 51.62 to 12.8972
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 5 aspheric surfaces. The focal length is 3.4068 to 17.187 mm at f/2.0626 to
5.59286, with a half field of 51.62 to 12.8972 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 3.4068 | 2.0626 | 51.62 | 24.101 | 2.6591 | 5.067475 |
| 2 | 7.6604 | 3.13606 | 28.5778 | 7.6281 | 9.9419 | 5.244166 |
| 3 | 17.187 | 5.59286 | 12.8972 | 0.5008 | 26.8802 | 5.001935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.513 | 0.4 | 1.883 / 40.8 | element 1 |
| 2 | 8.818 | 3.801 | air |  |
| 3 | 62.561 | 0.5 | 1.854 / 40.4 | element 2, asphere |
| 4 | 8.657 | 2.659 | air | asphere |
| 5 | 16.091 | 3.419 | 1.9858 / 19.1 | element 3 |
| 6 | 57.748 | d6 | air |  |
| 7 | 6.867 | 2.404 | 1.65547 / 40.2 | element 4 |
| 8 | 112.14 | 0.15 | air |  |
| 9 | 7.282 | 2.17 | 1.76801 / 49.2 | element 5, asphere |
| 10 | -12.164 | 0.008 | 1.56732 / 42.8 | element 6 |
| 11 | -12.164 | 0.3 | 1.91084 / 29.6 | element 7 |
| 12 | 4.789 | 1.571 | air |  |
| 13 | infinity | 1.338 | air | stop |
| 14 | -7.859 | 0.4 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -11.85 | 0.1 | air | asphere |
| 16 | 10.506 | 1.425 | 1.4948 / 80.5 | element 9 |
| 17 | -17.732 | d17 | air |  |
| 18 | 10.237 | 1.5 | 1.487 / 82 | element 10 |
| 19 | 47.865 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.81915 | 3.46941E-04 | -1.05286E-05 | 1.98691E-07 | -1.39198E-09 |
| 4 | 0 | 1.47872E-04 | -1.59511E-05 | 3.38338E-07 | -3.56802E-09 |
| 9 | 0 | -2.54018E-04 | -7.77061E-06 | -3.05015E-07 | 4.38948E-09 |
| 14 | 0 | 5.53123E-03 | -1.72108E-04 | 2.25238E-06 | -1.2678E-07 |
| 15 | 0 | 5.19401E-03 | -1.40377E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4068 | mm | 0.0136 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.06756 | mm | 0.0203 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 25.81 deg, position 1 | 3.56 | mm | 0.0712 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.6604 | mm | 0.0306 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.24435 | mm | 0.021 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 17.187 | mm | 0.0687 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.00249 | mm | 0.02 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 1.5799). The
  patent means something else, or the number was misread.
