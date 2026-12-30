# Camera lens, 10 elements, 104.99 mm, f/1.45

- lens: US10302905B2/example-3
- source: US10302905B2
- example: Example 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 104.99
- f_number: 1.45
- half_field_deg: 11.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, image-capturing device
comprising optical system and method for manufacturing optical system". It has 10 elements and one
aspheric surface. The focal length is 104.99 mm at f/1.45, with a half field of 11.63 degrees. The
table gives it focused at infinity and at 2 near distances, to a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.63 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d8 | d20 |
|---|---|---|---|
| 1 | infinity | 20 | 36.16199 |
| 2 | 3042.6662 | 15.14465 | 41.01735 |
| 3 | 860.2021 | 5.15469 | 51.0073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.1932 | 13.533 | 1.59201 / 67.05 | element 1 |
| 2 | 359.2303 | 0.1 | air |  |
| 3 | 57.5687 | 6.5 | 1.433852 / 95.25 | element 2 |
| 4 | 68.1172 | 0.1 | air |  |
| 5 | 45.4209 | 14.9 | 1.433852 / 95.25 | element 3 |
| 6 | 957.1515 | 1.5952 | air |  |
| 7 | 1254459.13 | 2.7917 | 1.57501 / 41.51 | element 4 |
| 8 | 31.8163 | d8 | air |  |
| 9 | 42.2905 | 3 | 1.5168 / 63.88 | element 5, asphere |
| 10 | 49.3064 | 8.46 | air |  |
| 11 | infinity | 8 | air | stop |
| 12 | -38.2116 | 1.2 | 1.60342 / 38.03 | element 6 |
| 13 | 48.6139 | 1.1 | air |  |
| 14 | 79.1234 | 5.2 | 1.755 / 52.34 | element 7 |
| 15 | -64.0912 | 0.1 | air |  |
| 16 | -158.4057 | 4 | 1.59319 / 67.9 | element 8 |
| 17 | -41.0735 | 2.6 | air |  |
| 18 | -24.626 | 1.2 | 1.58144 / 40.98 | element 9 |
| 19 | 97.9805 | 6.2 | 1.883 / 40.66 | element 10 |
| 20 | -36.0234 | d20 | air |  |
| 21 | infinity | 2 | 1.5168 / 63.88 |  |
| 22 | infinity | 1.05592 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 1.8015 | -3.3309E-06 | -2.52847E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 104.99 | mm | 0.42 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 38.536 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 1.05592 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.03333 |  | 0.0006 | printed | lens table of Example 3 in text.md |
| image_3 | paraxial image behind the last surface | position 3 | 1.05592 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| magnification_3 | magnification | position 3 | -0.11255 |  | 0.0011 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 8, 20 of the patent change with the object distance. The table gives all
  printed settings.
- Field: the patent prints 11.63 behind the sign for the full angle. It is the half field, as the
  image height of 21.6 mm shows.
