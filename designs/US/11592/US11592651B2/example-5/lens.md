# Zoom lens, 11 elements, 14.42 to 29.1 mm, f/4.1

- lens: US11592651B2/example-5
- source: US11592651B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.42 to 29.1
- f_number: 4.1
- half_field_deg: 58.12 to 36.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 11 elements and 4 aspheric surfaces. The focal
length is 14.42 to 29.1 mm at f/4.1, with a half field of 58.12 to 36.38 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.42 | 4.1 | 58.12 | 27.41 | 7.612 | 4 | 21.167635 |
| 2 | 20 | 4.1 | 48.25 | 13.108 | 6.891 | 4.721 | 28.041613 |
| 3 | 29.1 | 4.1 | 36.38 | 1.5 | 5.627 | 5.985 | 38.587799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.2124 | 1.847 | 1.6937 / 53.3 | element 1 |
| 2 | 13.5224 | 5.931 | air | asphere |
| 3 | 29.8996 | 2.955 | 1.76546 / 46.76 | element 2 |
| 4 | 20.2015 | 9.371 | air | asphere |
| 5 | -56.7035 | 1.847 | 1.74397 / 44.85 | element 3 |
| 6 | 78.5454 | 0.1 | air |  |
| 7 | 38.6421 | 8 | 1.69256 / 30.65 | element 4 |
| 8 | -69.1127 | d8 | air |  |
| 9 | 20.0487 | 3 | 1.49782 / 82.57 | element 5 |
| 10 | 72.6287 | 0.1 | air |  |
| 11 | 27.6135 | 1.5 | 1.74397 / 44.85 | element 6 |
| 12 | 10.8471 | 5.5 | 1.52004 / 55.25 | element 7 |
| 13 | 593.2004 | 2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 25.2391 | 6 | 1.49782 / 82.57 | element 8 |
| 16 | -20.0028 | 0.1 | air |  |
| 17 | -35.4088 | 2 | 1.85135 / 40.17 | element 9 |
| 18 | -716.0618 | d18 | air | asphere |
| 19 | -69.1806 | 2 | 1.74319 / 44.91 | element 10 |
| 20 | 16.9912 | 9 | 1.5168 / 63.88 | element 11 |
| 21 | -50.416 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 1.38355E-06 | 2.0762E-08 | -1.89816E-10 | 5.02341E-13 | 0 |
| 4 | -1 | 3.59847E-05 | 2.0888E-08 | 4.4628E-10 | -1.0058E-12 | 1.4206E-17 |
| 18 | -1 | 2.70717E-05 | 3.79198E-08 | 3.60945E-10 | 1.44176E-12 | 0 |
| 21 | -1 | 1.19458E-05 | 6.17241E-08 | -3.96485E-10 | 3.16643E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.42 | mm | 0.0577 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.168 | mm | 0.0847 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 58.12 deg, position 1 | 21.7 | mm | 0.434 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.042 | mm | 0.112 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.588 | mm | 0.154 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 22.739). The
  patent means something else, or the number was misread.
