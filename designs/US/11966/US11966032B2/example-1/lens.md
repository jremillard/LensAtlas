# Zoom lens, 10 elements, 16.48 to 48.5 mm, f/3.61 to 6.36

- lens: US11966032B2/example-1
- source: US11966032B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.61 to 6.36
- half_field_deg: 44.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 10 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.61 to 6.36, with a half field of
44.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.95 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.61 | 44.055 | 24.17 | 5.33 | 3.62 | 9.905783 |
| 2 | 35 | 5.25 | 22.0275 | 6.25 | 10.82 | 9.75 | 9.910404 |
| 3 | 48.5 | 6.36 | 44.055 | 2 | 13.69 | 14.82 | 9.929109 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.7973 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.4148 | 0.1 | 1.56093 / 36.64 | element 2 |
| 3 | 12.2663 | 4.97 | air | asphere |
| 4 | 17.5162 | 2.47 | 1.92286 / 20.88 | element 3 |
| 5 | 25.3582 | d5 | air |  |
| 6 | 19.6694 | 1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 14.6517 | 3.3 | 1.755 / 52.33 | element 5 |
| 8 | 162.3331 | 1.5 | air |  |
| 9 | 9 | 1.9 | air |  |
| 10 | 9.4378 | 0.7 | 1.953747 / 32.32 | element 6 |
| 11 | 6.7335 | 4 | 1.496997 / 81.61 | element 7 |
| 12 | -32.9446 | 1.4 | air |  |
| 13 | 18.1461 | 0.9 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 9.6929 | d14 | air |  |
| 15 | -34.3749 | 1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 40 | d16 | air | asphere |
| 17 | -176.2842 | 4.5 | 1.953747 / 32.32 | element 10 |
| 18 | -28.4688 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 5.57659E-05 | 1.55222E-07 | -1.40739E-10 | 6.89982E-13 |
| 6 | 0 | -1.51464E-05 | -2.85919E-08 | -4.84293E-10 | -8.67521E-12 |
| 13 | 0 | -7.39652E-05 | -1.6402E-06 | 1.08994E-07 | -1.80154E-09 |
| 15 | 0 | -2.45378E-04 | 2.50287E-06 | -2.00932E-08 | 1.64201E-10 |
| 16 | 0 | -2.07691E-04 | 2.92258E-06 | -2.50531E-08 | 1.04781E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.055 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 9.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.825). The
  patent means something else, or the number was misread.
