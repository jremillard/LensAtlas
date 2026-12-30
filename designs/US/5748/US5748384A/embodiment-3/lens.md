# Zoom lens, 9 elements, 29 to 77 mm, f/3.5 to 5.6

- lens: US5748384A/embodiment-3
- source: US5748384A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77
- f_number: 3.5 to 5.6
- half_field_deg: 38.3 to 15.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements
and 1 aspheric surface. The focal length is 29 to 77 mm at f/3.5 to 5.6, with a half field of 38.3
to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.3 | 38.13 | 2.52 | 14.35 | 36.91343 |
| 2 | 55 | 4.5 | 21.3 | 9.79 | 9.71 | 7.16 | 51.88458 |
| 3 | 77 | 5.6 | 15.4 | 1.53 | 15.36 | 1.51 | 63.64453 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 429.731 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 21.859 | 0.2 | 1.53256 / 45.9 | thin resin layer |
| 3 | 19.077 | 4 | air | asphere |
| 4 | 27.825 | 3.76 | 1.84666 / 23.8 | element 2 |
| 5 | 41.44 | d5 | air |  |
| 6 | 83.234 | 2.44 | 1.7725 / 49.6 | element 3 |
| 7 | -61.352 | 0.1 | air |  |
| 8 | 19.315 | 3.46 | 1.48749 / 70.2 | element 4 |
| 9 | -107.906 | 1.1 | 1.80518 / 25.4 | element 5 |
| 10 | 51.6 | 1.52 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -61.697 | 3 | 1.84666 / 23.8 | element 6 |
| 13 | -26.158 | 1.1 | 1.58144 / 40.7 | element 7 |
| 14 | 49.258 | d14 | air |  |
| 15 | 770.778 | 3.67 | 1.71299 / 53.9 | element 8 |
| 16 | -26.066 | 1.76 | air |  |
| 17 | -16.923 | 1.1 | 1.80518 / 25.4 | element 9 |
| 18 | -23.852 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.70896E-06 | 1.54255E-08 | -3.18991E-11 | 2.89932E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the same back focus at all three positions. It is the one of the first position
  (traced); the image distances of the other two are calculated.
- The stop has a row of its own here. Surfaces after row 11 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
