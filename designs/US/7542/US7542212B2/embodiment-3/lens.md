# Zoom lens, 11 elements, 1 to 39.743 mm, f/1.9 to 4

- lens: US7542212B2/embodiment-3
- source: US7542212B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 39.743
- f_number: 1.9 to 4
- half_field_deg: 32.5 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 11
elements and 4 aspheric surfaces. The focal length is 1 to 39.743 mm at f/1.9 to 4, with a half
field of 32.5 to 1.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.9 | 32.5 | 0.436 | 11.75 | 4.028 | 2.459 | 1.076123 |
| 2 | 6.304 | not given | not given | 8.208 | 3.978 | 2.298 | 4.189 | 1.083288 |
| 3 | 39.743 | 4 | 1.35 | 11.673 | 0.513 | 5.606 | 0.881 | 1.120999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.976 | 0.513 | 1.84666 / 23.78 | element 1 |
| 2 | 11.816 | 2.057 | 1.48749 / 70.44 | element 2 |
| 3 | -49.732 | 0.077 | air |  |
| 4 | 10.807 | 1.155 | 1.7725 / 49.62 | element 3 |
| 5 | 34.265 | d5 | air |  |
| 6 | 15.823 | 0.231 | 1.834 / 37.34 | element 4 |
| 7 | 2.455 | 1.476 | air |  |
| 8 | -3.933 | 0.501 | 1.6968 / 55.46 | element 5 |
| 9 | 3.134 | 0.814 | 1.84666 / 23.78 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.564 | air | stop |
| 12 | 2.559 | 1.282 | 1.5247 / 56.24 | element 7, asphere |
| 13 | 2.635 | d13 | air |  |
| 14 | 4.321 | 0.941 | 1.58313 / 59.46 | element 8, asphere |
| 15 | infinity | 0.231 | 1.84666 / 23.78 | element 9 |
| 16 | 4.944 | 0.884 | 1.6968 / 55.46 | element 10 |
| 17 | -6.198 | d17 | air |  |
| 18 | 7.679 | 0.513 | 1.5247 / 56.24 | element 11, asphere |
| 19 | 7.504 | 0.513 | air | asphere |
| 20 | infinity | 0.798 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -3.2982E-03 | -3.4556E-04 | -9.824E-05 | 4.9579E-06 |
| 14 | 0 | -3.7751E-03 | -3.6154E-04 | 1.7272E-04 | -3.0961E-05 |
| 18 | 0 | -2.3657E-02 | 5.894E-02 | -4.2408E-02 | 1.0809E-02 |
| 19 | 0 | -3.3722E-02 | 9.9116E-02 | -8.26E-02 | 2.4644E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 6.304 | mm | 0.0252 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 39.743 | mm | 0.326 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
