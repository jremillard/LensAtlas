# Zoom lens, 6 elements, 29.83 to 122.5 mm, f/4.2 to 15.8

- lens: US6545820B2/embodiment-3
- source: US6545820B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.83 to 122.5
- f_number: 4.2 to 15.8
- half_field_deg: 36.5 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 29.83 to 122.5 mm at f/4.2 to 15.8, with a half field of 36.5
to 10 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29.83 | 4.2 | 36.5 | 10.72 | 8.756588 |
| 2 | 83.4 | 10.8 | 14.6 | 3.39 | 57.169843 |
| 3 | 122.5 | 15.8 | 10 | 2.08 | 92.750067 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.393 | 1.88 | 1.834 / 37.2 | element 1 |
| 2 | -37.704 | 0.13 | air |  |
| 3 | 26.728 | 5.39 | 1.48749 / 70.2 | element 2 |
| 4 | -9.4 | 1.5 | 1.834 / 37.2 | element 3 |
| 5 | -57.488 | 0.13 | air |  |
| 6 | 30.06 | 3.38 | 1.73077 / 40.5 | element 4 |
| 7 | -13.908 | d7 | air | asphere |
| 8 | -82.529 | 3.01 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -32.52 | 3.98 | air |  |
| 10 | -9.4 | 1.75 | 1.804 / 46.6 | element 6 |
| 11 | -56.559 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 9.68E-05 | 1.374E-07 | -9E-10 |
| 8 | 0 | 9.53E-05 | -1.674E-07 | 1.348E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.83 | mm | 0.119 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.77 | mm | 0.0351 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 83.4 | mm | 0.334 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.28 | mm | 0.229 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 122.5 | mm | 0.49 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 92.68 | mm | 0.371 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A8. The table gives -1.348E-08, and this file uses 1.348E-08
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 5 times smaller, and over the field about 7 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
