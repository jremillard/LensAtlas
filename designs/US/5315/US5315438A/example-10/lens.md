# Zoom lens, 8 elements, 10.3 to 26.2 mm, f/2.7

- lens: US5315438A/example-10
- source: US5315438A
- example: Example 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 26.2
- f_number: 2.7
- half_field_deg: 22.2 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 10.3 to 26.2 mm at f/2.7, with a half field of 22.2 to 9.1
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 2.7 | 22.2 | 1.017 | 0.8 | 11.304 | 1.160389 |
| 2 | 16.5 | 2.7 | 14.3 | 6.709 | 2.084 | 4.328 | 1.16056 |
| 3 | 26.2 | 2.7 | 9.1 | 11.121 | 0.8 | 1.2 | 1.160674 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.6881 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 12.6763 | 0.1 | air |  |
| 3 | 13.0173 | 3.9946 | 1.6968 / 56.49 | element 2 |
| 4 | 171.4669 | d4 | air |  |
| 5 | -104.819 | 0.7 | 1.6968 / 56.49 | element 3 |
| 6 | 9.5107 | 1.3789 | air |  |
| 7 | -27.604 | 0.7 | 1.617 / 62.79 | element 4 |
| 8 | 29.8089 | d8 | air |  |
| 9 | 21.0985 | 1.3747 | 1.84666 / 23.78 | element 5 |
| 10 | 64.3709 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 4.9976 | 3.6797 | 1.72 / 50.25 | element 6, asphere |
| 13 | 813.6221 | 0.042 | air |  |
| 14 | 13.1466 | 0.7 | 1.80518 / 25.43 | element 7 |
| 15 | 3.4291 | 0.6365 | air | asphere |
| 16 | 4.7753 | 2.1761 | 1.6935 / 53.23 | element 8 |
| 17 | 10.488 | 3.5862 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.4141E-04 | -9.2413E-06 | -1.3878E-06 |
| 15 | 0 | 7.3911E-04 | 8.8666E-05 | -1.0889E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 26.2 | mm | 0.105 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 16.605). The
  printed focal length of the middle position is probably rounded or nominal.
