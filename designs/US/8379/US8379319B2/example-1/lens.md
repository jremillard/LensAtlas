# Zoom lens, 10 elements, 5.55 to 52.43 mm, f/3.58 to 5.98

- lens: US8379319B2/example-1
- source: US8379319B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.55 to 52.43
- f_number: 3.58 to 5.98
- half_field_deg: 37.72 to 4.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 5.55 to
52.43 mm at f/3.58 to 5.98, with a half field of 37.72 to 4.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.55 | 3.58 | 37.72 | 0.9 | 10.45 | 4.1328 | 3.549 | 0.420046 |
| 2 | 27.07 | 4.89 | 8.55 | 15.898 | 1.5465 | 5.9161 | 8.9022 | 0.413818 |
| 3 | 52.43 | 5.98 | 4.35 | 20.3998 | 0.7501 | 15.3703 | 3.3954 | 0.384519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.8697 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 32.529 | 2.9 | 1.49782 / 82.56 | element 2 |
| 3 | -188.7111 | 0.1 | air |  |
| 4 | 21.4921 | 2.45 | 1.729157 / 54.68 | element 3 |
| 5 | 55.4898 | d5 | air |  |
| 6 | 62.3072 | 0.9 | 1.85135 / 40.04 | element 4, asphere |
| 7 | 5.2329 | 2.55 | air | asphere |
| 8 | -20.6162 | 0.6 | 1.816 / 46.62 | element 5 |
| 9 | 15.8728 | 0.4 | air |  |
| 10 | 10.5118 | 1.25 | 1.94595 / 17.98 | element 6 |
| 11 | 54.1423 | d11 | air |  |
| 12 | infinity | 0.45 | air |  |
| 13 | 6.0329 | 2.2 | 1.59252 / 67.87 | element 7, stop, asphere |
| 14 | -11.9281 | 0.6 | air | asphere |
| 15 | 6.108 | 1.7 | 1.696797 / 55.53 | element 8 |
| 16 | -19.41 | 0.4 | 1.90366 / 31.27 | element 9 |
| 17 | 3.8342 | d17 | air |  |
| 18 | 9.8693 | 2.7 | 1.48749 / 70.45 | element 10 |
| 19 | -45.6869 | d19 | air |  |
| 20 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.39 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.5493E-04 | -3.024E-06 | 0 | 0 |
| 7 | -0.2571 | 6.2078E-04 | 3.0331E-05 | 6.4692E-08 | 7.4486E-08 |
| 13 | -0.8618 | -3.2437E-04 | -1.4481E-06 | 0 | 0 |
| 14 | 0 | 1.3969E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.55 | mm | 0.0222 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82718 | mm | 0.0193 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.72 deg, position 1 | 4.05 | mm | 0.081 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 27.07 | mm | 0.108 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.17393 | mm | 0.0407 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 52.43 | mm | 0.21 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.63761 | mm | 0.0262 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
