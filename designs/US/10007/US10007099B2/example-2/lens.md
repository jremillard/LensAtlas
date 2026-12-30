# Zoom lens, 13 elements, 14.26 to 99.06 mm, f/3.6 to 5.5

- lens: US10007099B2/example-2
- source: US10007099B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.26 to 99.06
- f_number: 3.6 to 5.5
- half_field_deg: 37.18 to 6.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 13 elements and 4 aspheric surfaces. The focal length
is 14.26 to 99.06 mm at f/3.6 to 5.5, with a half field of 37.18 to 6.23 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.26 | 3.6 | 37.182 | 2.249 | 26.227 | 2.373 | 2.805 | 13.702 | 1.109783 |
| 2 | 37.59 | 5 | 16.053 | 14.243 | 8.973 | 4.308 | 8.179 | 14.289 | 1.197581 |
| 3 | 99.06 | 5.5 | 6.231 | 28.562 | 2.081 | 14.711 | 2.115 | 13.631 | 1.055071 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.466 | 1.2 | 1.8467 / 23.78 | element 1 |
| 2 | 31.613 | 5.943 | 1.497 / 81.61 | element 2 |
| 3 | 250.961 | 0.1 | air |  |
| 4 | 44.01 | 3.874 | 1.6968 / 55.46 | element 3 |
| 5 | 226.794 | d5 | air |  |
| 6 | -851.489 | 0.8 | 1.9108 / 35.25 | element 4 |
| 7 | 10.873 | 4.711 | air |  |
| 8 | -35.933 | 0.8 | 1.8042 / 46.5 | element 5 |
| 9 | 443.298 | 0.166 | air |  |
| 10 | 20.941 | 2.943 | 1.9229 / 20.88 | element 6 |
| 11 | -82.2 | 0.8 | 1.8348 / 42.72 | element 7 |
| 12 | 37.313 | d12 | air |  |
| 13 | infinity | 0.1 | air | stop |
| 14 | 16.355 | 4.031 | 1.7308 / 40.5 | element 8, asphere |
| 15 | -24.902 | 2.084 | air | asphere |
| 16 | -24.142 | 1.883 | 1.9037 / 31.31 | element 9 |
| 17 | 13.821 | 6.282 | 1.497 / 81.61 | element 10 |
| 18 | -11.79 | d18 | air |  |
| 19 | -802.917 | 4.2 | 1.5891 / 61.25 | element 11, asphere |
| 20 | -35.42 | d20 | air | asphere |
| 21 | -86.192 | 0.8 | 1.8348 / 42.72 | element 12 |
| 22 | 21.05 | 3.674 | air |  |
| 23 | 44.976 | 2.646 | 1.673 / 38.15 | element 13 |
| 24 | -88.794 | d24 | air |  |
| 25 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -5.4651E-06 | 1.0123E-07 | 9.6859E-09 |
| 15 | 0 | 8.2055E-05 | 1.3694E-07 | 9.7214E-09 |
| 19 | 0 | -1.1413E-04 | -7.1734E-07 | 0 |
| 20 | 0 | -1.1072E-04 | -4.8996E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.26 | mm | 0.057 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05 | mm | 0.00713 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.182 deg, position 1 | 9.721 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37.59 | mm | 0.15 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 99.06 | mm | 0.396 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.10978). The
  patent means something else, or the number was misread.
