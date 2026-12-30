# Zoom lens, 9 elements, 4.64 to 52.39 mm, f/3.48 to 6.25

- lens: US10101568B2/example-2
- source: US10101568B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.64 to 52.39
- f_number: 3.48 to 6.25
- half_field_deg: 42.26 to 4.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical device, and method for
manufacturing the zoom lens". It has 9 elements and 6 aspheric surfaces. The focal length is 4.64 to
52.39 mm at f/3.48 to 6.25, with a half field of 42.26 to 4.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.64 | 3.48 | 42.26 | 0.4 | 11.8494 | 4.4878 | 3.2558 |
| 2 | 23.7 | 5.11 | 9.74 | 11.1982 | 2.0994 | 4.9976 | 9.6423 |
| 3 | 52.39 | 6.25 | 4.36 | 15.6478 | 0.3004 | 15.9645 | 3.7288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.8948 | 0.5 | 1.84666 / 23.8 | element 1 |
| 2 | 12.372 | 3.3 | 1.59252 / 67.86 | element 2 |
| 3 | -243.0567 | d3 | air | asphere |
| 4 | -74.5845 | 0.4 | 1.883 / 40.66 | element 3 |
| 5 | 6.1762 | 1.9 | air |  |
| 6 | -17.7965 | 0.6 | 1.5311 / 55.91 | element 4, asphere |
| 7 | 8.4247 | 0.3 | air | asphere |
| 8 | 7.7131 | 1.15 | 1.94595 / 17.98 | element 5 |
| 9 | 17.3242 | d9 | air |  |
| 10 | infinity | 0.25 | air | stop |
| 11 | 5.3279 | 1.7 | 1.58913 / 61.24 | element 6, asphere |
| 12 | -11.5395 | 0.2 | air | asphere |
| 13 | 3.8789 | 1.1 | 1.56883 / 56 | element 7 |
| 14 | 16.5298 | 0.3 | 2.001 / 29.14 | element 8 |
| 15 | 3.3083 | d15 | air |  |
| 16 | 9.2913 | 1.75 | 1.5311 / 55.91 | element 9, asphere |
| 17 | 67.0004 | d17 | air |  |
| 18 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 19 | infinity | 0.39 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.38077E-05 | -1.27084E-08 | 0 |
| 6 | 0 | -1.4234E-03 | 1.07169E-04 | -1.91048E-06 |
| 7 | 0 | -1.0982E-03 | 1.41958E-04 | -2.83155E-06 |
| 11 | -1.7203 | 5.27733E-04 | 0 | 0 |
| 12 | 0 | 4.55539E-04 | 0 | 0 |
| 16 | 0 | -4.64422E-05 | 2.29199E-06 | 2.77043E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.64 | mm | 0.0186 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 4.9558 | mm | 0.0198 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.26 deg, position 1 | 3.15 | mm | 0.063 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 23.7 | mm | 0.0948 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 11.34227 | mm | 0.0454 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 52.39 | mm | 0.21 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 5.4288 | mm | 0.0262 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
