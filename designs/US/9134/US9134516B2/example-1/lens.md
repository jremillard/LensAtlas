# Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8

- lens: US9134516B2/example-1
- source: US9134516B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 12.6
- f_number: 3.6 to 5.8
- half_field_deg: 50.25 to 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 6.9 to
12.6 mm at f/3.6 to 5.8, with a half field of 50.25 to 32.15 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d19 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.6 | 50.25 | 17.61 | 13.749339 |
| 2 | 9.5 | 4.5 | 39.95 | 8.39 | 17.726204 |
| 3 | 12.6 | 5.8 | 32.15 | 2.5 | 22.369266 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 1.6 | 1.693501 / 53.2 | element 1 |
| 2 | 8.7212 | 8.5 | air | asphere |
| 3 | 200 | 1 | 1.77377 / 47.26 | element 2 |
| 4 | 15.2455 | 4.925 | air | asphere |
| 5 | 55.1429 | 1 | 1.49782 / 82.51 | element 3 |
| 6 | 12.5779 | 3.2623 | 1.834 / 37.16 | element 4 |
| 7 | 52.4625 | d7 | air |  |
| 8 | 24.6817 | 1.2 | 1.58144 / 40.95 | element 5 |
| 9 | 440.2055 | 4.21 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 11.2454 | 2 | 1.49782 / 82.56 | element 6 |
| 12 | -21.2724 | 0.8 | 1.744 / 44.82 | element 7 |
| 13 | 24.8416 | 1.5 | air |  |
| 14 | 15.1047 | 0.8 | 1.719995 / 50.23 | element 8 |
| 15 | 8.4328 | 2.3031 | 1.49782 / 82.56 | element 9 |
| 16 | -56.9377 | 5.3 | air |  |
| 17 | 34.2651 | 4 | 1.49782 / 82.56 | element 10 |
| 18 | -8.6697 | 1 | 1.77377 / 47.26 | element 11 |
| 19 | -28.5871 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.6939 | 1.8745E-04 | -7.97892E-07 | 8.73931E-09 | -4.94201E-11 |
| 4 | -7.8231 | 3.35058E-04 | -2.39539E-06 | 2.38579E-08 | -4.33031E-11 |
| 19 | -7.8154 | 4.2451E-05 | -4.63286E-07 | 1.76308E-08 | -1.79833E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.75 | mm | 0.055 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.25 deg, position 1 | 7.95 | mm | 0.159 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.72 | mm | 0.0709 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.37 | mm | 0.0895 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
