# Zoom lens, 15 elements, 14 to 42 mm, f/1.6

- lens: US4465342A/embodiment-5
- source: US4465342A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: 1.6
- half_field_deg: 21.45 to 7.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and 3 aspheric
surfaces. The focal length is 14 to 42 mm at f/1.6, with a half field of 21.45 to 7.45 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 14 | 1.6 | 21.45 | 1.0818 | 14.2166 | 10.79353 |
| 2 | 23.8 | 1.6 | not given | 10.4206 | 9.4556 | 10.79346 |
| 3 | 42 | 1.6 | 7.45 | 16.2018 | 0.6137 | 10.79337 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.2 | 7.5 | 1.6516 / 58.6 | element 1 |
| 2 | -38.448 | 1.1 | 1.84666 / 23.9 | element 2 |
| 3 | -83.901 | 0.21 | 1.55 / 35.4 | element 3 |
| 4 | -64.273 | d4 | air | asphere |
| 5 | 659.736 | 0.9 | 1.7725 / 49.6 | element 4 |
| 6 | 16.915 | 0.15 | 1.55 / 35.4 | element 5 |
| 7 | 14.351 | 3.1 | air | asphere |
| 8 | -16.132 | 0.9 | 1.834 / 37.2 | element 6 |
| 9 | 15.609 | 2.9 | 1.84666 / 23.9 | element 7 |
| 10 | -40.884 | d10 | air |  |
| 11 | 14.266 | 6.3 | 1.6779 / 55.4 | element 8 |
| 12 | infinity | 0.7 | 1.80518 / 25.4 | element 9 |
| 13 | 22.441 | 0.1 | 1.55 / 35.4 | element 10 |
| 14 | 35.996 | 2.1 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 19.344 | 2.8 | 1.7725 / 49.6 | element 11 |
| 17 | 192.696 | 0.2 | air |  |
| 18 | 12.46 | 3.18 | 1.7725 / 49.6 | element 12 |
| 19 | 92.413 | 0.89 | air |  |
| 20 | 26.314 | 1 | 1.80518 / 25.4 | element 13 |
| 21 | 6.311 | 2.95 | air |  |
| 22 | 37.932 | 1 | 1.834 / 37.2 | element 14 |
| 23 | 12.966 | 0.47 | air |  |
| 24 | 11.143 | 2.28 | 1.8061 / 40.9 | element 15 |
| 25 | -86.387 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 6.5747E-06 | -6.3596E-09 |
| 7 | 0 | -3.6487E-05 | 4.1893E-09 |
| 14 | 0 | 1.3701E-04 | 5.7667E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | Embodiment 5 in text.md |
| fg1 | focal length of the first group, surfaces 1 to 4 |  | 41.1 | mm | 0.02 | printed | Embodiment 5 in text.md |
| fg2 | focal length of the second group, surfaces 5 to 10 |  | -12.42 | mm | 0.02 | printed | Embodiment 5 in text.md |
| fg3 | focal length of the third group, surfaces 11 to 25 |  | 16.657 | mm | 0.02 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 4, 7 and 14 are aspheric thin layers of resin (index 1.55) on glass. The formula is an
  image in the text; the printed B and C are taken as the terms of the powers 4 and 6, and with them
  the rays meet at all three positions.
- Surface 15 is a plane without glass, taken as the diaphragm.
- The radius of surface 5 is printed as 859.736. Used here: 659.736. With it the focal length of the
  second group is -12.42 as printed and the image stays in one place at all three positions; with
  the printed number it moves by 0.09 mm.
- The rows behind the last lens (surfaces 26 or 27) have lost their numbers in the text. They belong
  to a plane filter and are left out, so the image distance is that without it.
- The table was read by an AI from the text of the patent and traced before it was taken.
