# Zoom lens, 11 elements, 4.63 to 61.5 mm, f/3.47 to 6.1

- lens: US8995064B2/example-2
- source: US8995064B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 61.5
- f_number: 3.47 to 6.1
- half_field_deg: 42.3 to 3.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus, and method for
manufacturing zoom lens". It has 11 elements and 2 aspheric surfaces. The focal length is 4.63 to
61.5 mm at f/3.47 to 6.1, with a half field of 42.3 to 3.69 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.47 | 42.3 | 0.9356 | 13.2196 | 5.8446 | 3.6761 | 0.400178 |
| 2 | 25 | 5.24 | 9.2 | 15.1545 | 2.0216 | 5.4441 | 12.8974 | 0.39981 |
| 3 | 61.5 | 6.1 | 3.69 | 21.806 | 0.75 | 20.5198 | 2.5 | 0.400043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.6215 | 1.0246 | 1.92286 / 20.88 | element 1 |
| 2 | 33.4397 | 1.7903 | 1.49782 / 82.57 | element 2 |
| 3 | -103.5169 | 0.1 | air |  |
| 4 | 21.0388 | 1.9979 | 1.72916 / 54.61 | element 3 |
| 5 | 48.7444 | d5 | air |  |
| 6 | -70.788 | 0.7186 | 1.883 / 40.66 | element 4 |
| 7 | 5.6866 | 1.9 | air |  |
| 8 | -19.902 | 0.6 | 1.883 / 40.66 | element 5 |
| 9 | 15.1586 | 0.4 | air |  |
| 10 | 11.4098 | 1.3583 | 1.94595 / 17.98 | element 6 |
| 11 | -490.2556 | d11 | air |  |
| 12 | infinity | 0.45 | air | stop |
| 13 | 5.0795 | 1.5309 | 1.6779 / 54.89 | element 7, asphere |
| 14 | -204.9622 | 0.7748 | air |  |
| 15 | 9.6996 | 0.6 | 2.00069 / 25.46 | element 8 |
| 16 | 4.3732 | 0.4373 | air |  |
| 17 | 10.7905 | 1.8182 | 1.49782 / 82.57 | element 9 |
| 18 | -28.9052 | d18 | air |  |
| 19 | 16.9034 | 1.7715 | 1.77377 / 47.25 | element 10, asphere |
| 20 | -32.1228 | 0.2518 | air |  |
| 21 | -26.8909 | 0.6 | 1.84666 / 23.8 | element 11 |
| 22 | 182.544 | d22 | air |  |
| 23 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.39 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.379 | -3.52091E-04 | -6.99485E-06 | 0 | 1.91369E-09 |
| 19 | 0 | 2.24029E-05 | 2.12428E-06 | -7.86881E-08 | 1.91369E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.3 deg, position 1 | 3.5 | mm | 0.07 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 61.5 | mm | 0.246 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.37112). The
  patent means something else, or the number was misread.
