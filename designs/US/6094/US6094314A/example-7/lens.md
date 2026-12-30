# Zoom lens, 4 elements, 5.3 to 16 mm, f/2.71 to 2.84

- lens: US6094314A/example-7
- source: US6094314A
- example: Example 7 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 16
- f_number: 2.71 to 2.84
- half_field_deg: 30 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 3
aspheric surfaces. The focal length is 5.3 to 16 mm at f/2.71 to 2.84, with a half field of 30 to
10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d7 | d9 | d12 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 2.71 | 30 | 1.9213 | 47.12811 | 4.22036 | 2.81446 | 3.53461 | 7.052732 |
| 2 | 8.6 | 2.75 | 19.5 | 20.95812 | 28.12274 | 3.81721 | 2.68642 | 4.19918 | 6.897587 |
| 3 | 16 | 2.84 | 10.8 | 39.02161 | 10.00368 | 2.14906 | 3.53147 | 6.58813 | 5.367176 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.219433 | 6.944078 | 1.517277 / 69.56 | element 1 |
| 2 | 212.231179 | d2 | air |  |
| 3 | -143.65686 | 2.134578 | 1.582672 / 46.39 | element 2 |
| 4 | 17.998891 | d4 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | -23.185153 | 8.328745 | 1.51633 / 64.15 | element 3, asphere |
| 7 | -9.7073 | d7 | air |  |
| 8 | 25.5867 | 4.434599 | 1.51633 / 64.15 | element 4 |
| 9 | -19.609329 | d9 | air |  |
| 10 | 87560.744 | 0 | 1001 / -3.453391 | diffractive layer, asphere |
| 11 | infinity | 1.5 | 1.49241 / 57.66 | plate |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.7325952 | 1.517283E-05 | -2.702726E-07 | 1.789347E-09 | -4.480393E-12 |
| 6 | 32.72755 | -2.146373E-05 | -4.704492E-05 | 8.698911E-06 | -3.794002E-07 |
| 10 | 74.06183 | -5.336351E-08 | -3.092109E-09 | 1.009923E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.0344 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a layer without thickness and with
  index 1001 at the d line (ultra-high index method), one face of which is an asphere with a tiny
  difference in shape. In the real lens a grating on the flat plate behind it does this.
- The printed back focus f_B, 8.69, 9.13 and 8.87, does not fit. The table gives 7.05, 6.90 and
  5.37, which are the numbers printed for example 6 (7.05, 6.90, 5.34), so the patent has exchanged
  the lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
