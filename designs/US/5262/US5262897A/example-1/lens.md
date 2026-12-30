# Zoom lens, 10 elements, 28.7 to 82 mm, f/3.5 to 6.5

- lens: US5262897A/example-1
- source: US5262897A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 82
- f_number: 3.5 to 6.5
- half_field_deg: 36.95 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
1 aspheric surface. The focal length is 28.7 to 82 mm at f/3.5 to 6.5, with a half field of 36.95 to
14.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.5 | 36.95 | 30.614 | 0.998 | 11.53554 |
| 2 | 48.5 | 4.7 | 24 | 13.169 | 10.977 | 13.32391 |
| 3 | 82 | 6.5 | 14.75 | 1.153 | 23.005 | 23.92759 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.804 | 1.8061 / 40.95 | element 1 |
| 2 | 25.5777 | 4.4414 | air |  |
| 3 | 184.0974 | 1.4158 | 1.8044 / 39.58 | element 2 |
| 4 | 46.6172 | 0.9004 | air |  |
| 5 | 31.9792 | 5.2236 | 1.72151 / 29.24 | element 3 |
| 6 | -3630.62 | d6 | air |  |
| 7 | 15.7299 | 5 | 1.60729 / 59.38 | element 4 |
| 8 | -58.064 | 1.5 | 1.80518 / 25.43 | element 5 |
| 9 | -168.6544 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 19.2104 | 4.8169 | 1.51633 / 64.15 | element 6, asphere |
| 12 | -15.8262 | 2 | 1.8061 / 40.95 | element 7 |
| 13 | 19.1937 | 2.563 | air |  |
| 14 | -232.2091 | 3.7 | 1.59551 / 39.21 | element 8 |
| 15 | -17.5731 | 9.0117 | air |  |
| 16 | -11.164 | 1 | 1.741 / 52.68 | element 9 |
| 17 | -48.9742 | d17 | air |  |
| 18 | -154.1875 | 4.6 | 1.5725 / 57.76 | element 10 |
| 19 | -34.1504 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.4707E-05 | -1.536E-07 | -7.7535E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 82 | mm | 0.328 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves out the thickness d18 of the last lens. 4.6 mm is calculated: with it the three
  printed focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
