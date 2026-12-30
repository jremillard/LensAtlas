# Zoom lens, 10 elements, 16.48 to 48.56 mm, f/3.49 to 6.72

- lens: US11966032B2/example-4
- source: US11966032B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.56
- f_number: 3.49 to 6.72
- half_field_deg: 43.805 to 16.055
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
equipment, and method for producing variable magnification optical system". It has 10 elements and 5
aspheric surfaces. The focal length is 16.48 to 48.56 mm at f/3.49 to 6.72, with a half field of
43.805 to 16.055 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.49 | 43.805 | 23.92 | 7.15 | 3.26 | 9.552826 |
| 2 | 34.95 | 5.18 | 21.5 | 5.99 | 11.38 | 11.18 | 9.887567 |
| 3 | 48.56 | 6.72 | 16.055 | 2 | 13.4 | 18.49 | 8.70676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.182 | 1.2 | 1.83481 / 42.73 | element 1 |
| 2 | 13.8308 | 0.1 | 1.56093 / 36.64 | element 2 |
| 3 | 12.7005 | 4.7 | air | asphere |
| 4 | 18.7978 | 2.47 | 1.92286 / 20.88 | element 3 |
| 5 | 28.2383 | d5 | air |  |
| 6 | 15.6168 | 1.1 | 1.83441 / 37.28 | element 4, asphere |
| 7 | 10.3108 | 3 | 1.755 / 52.33 | element 5 |
| 8 | 202.8228 | 1.5 | air |  |
| 9 | infinity | 2.3 | air | stop |
| 10 | 57.1584 | 1.1 | 1.953747 / 32.32 | element 6 |
| 11 | 15.9047 | 3.5 | 1.496997 / 81.61 | element 7 |
| 12 | -19.4256 | 1.4 | air |  |
| 13 | 9.6189 | 1.1 | 1.801387 / 45.45 | element 8, asphere |
| 14 | 9.2769 | d14 | air |  |
| 15 | -22.2675 | 1.1 | 1.801387 / 45.45 | element 9, asphere |
| 16 | 150 | d16 | air | asphere |
| 17 | -114.9236 | 4 | 1.953747 / 32.32 | element 10 |
| 18 | -30.5298 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.01896E-05 | 8.69299E-08 | -1.6231E-10 | -1.75455E-13 |
| 6 | 0 | -2.32045E-05 | -3.43812E-07 | 7.1177E-09 | -8.59494E-11 |
| 13 | 0 | -4.01902E-05 | 4.96254E-07 | -5.88669E-08 | 1.11602E-09 |
| 15 | 0 | 5.77251E-05 | -2.91771E-06 | 5.88232E-08 | -3.04864E-10 |
| 16 | 0 | 1.05257E-04 | -2.44529E-06 | 4.19957E-08 | -2.44101E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.55 | mm | 0.0382 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.805 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 34.95 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.89 | mm | 0.0396 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 48.56 | mm | 0.194 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.71 | mm | 0.0348 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 13.823). The
  patent means something else, or the number was misread.
- Surface 9 is the plane stop. The file had its number, 9, as radius.
