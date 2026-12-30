# Zoom lens, 9 elements, 29 to 68 mm, f/4

- lens: US5748384A/embodiment-2
- source: US5748384A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 4
- half_field_deg: 38.3 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements
and 1 aspheric surface. The focal length is 29 to 68 mm at f/4, with a half field of 38.3 to 17.4
degrees. The table gives 3 positions.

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
| 1 | 29 | 4 | 38.3 | 32.7 | 1.13 | 15.39 | 36.70874 |
| 2 | 52.8 | 4 | 22.1 | 8.1 | 9.32 | 7.19 | 50.6935 |
| 3 | 68 | 4 | 17.4 | 2 | 14.19 | 2.32 | 59.02185 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -900 | 1.7 | 1.60311 / 60.7 | element 1 |
| 2 | 20.698 | 0.5 | 1.5254 | thin resin layer |
| 3 | 17.567 | 5.4 | air | asphere |
| 4 | 28.98 | 3.68 | 1.84666 / 23.8 | element 2 |
| 5 | 41.2 | d5 | air |  |
| 6 | 105.52 | 2.92 | 1.72916 / 54.7 | element 3 |
| 7 | -58.575 | 0.1 | air |  |
| 8 | 19.783 | 5.08 | 1.48749 / 70.2 | element 4 |
| 9 | -128.547 | 1.3 | 1.81786 / 23.7 | element 5 |
| 10 | 64 | 1.92 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -263.618 | 1.58 | 1.80518 / 25.4 | element 6 |
| 13 | -64.516 | 1.3 | 1.6968 / 55.5 | element 7 |
| 14 | 52.387 | d14 | air |  |
| 15 | -993.485 | 3.78 | 1.72916 / 54.7 | element 8 |
| 16 | -25.674 | 1.43 | air |  |
| 17 | -16.202 | 1.3 | 1.80518 / 25.4 | element 9 |
| 18 | -21.88 | d18 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 6.66032E-06 | 2.80034E-09 | 1.09723E-11 | -2.43096E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 52.8 | mm | 0.211 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the same back focus at all three positions. It is the one of the first position
  (traced); the image distances of the other two are calculated.
- The stop has a row of its own here. Surfaces after row 11 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
