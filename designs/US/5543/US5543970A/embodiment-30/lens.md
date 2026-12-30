# Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 1.98

- lens: US5543970A/embodiment-30
- source: US5543970A
- example: Embodiment 30 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.85 to 1.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9.25 to 52.5 mm at f/1.85 to 1.98. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 1.98 | 33.771 | 1 | 13 | 5 | 14.77017 |
| 2 | 19 | 2 | 16.411 | 18.36 | 10.426 | 7.574 | 14.77282 |
| 3 | 9.25 | 1.85 | 2 | 32.771 | 12.48 | 5.52 | 14.77342 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.167 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 21.426 | 1.4 | air |  |
| 3 | 22.821 | 5.3 | 1.713 / 53.93 | element 2 |
| 4 | 181.786 | d4 | air |  |
| 5 | -1446.55 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.252 | 4 | air |  |
| 7 | 53.913 | 2.2 | 1.84666 / 23.82 | element 4 |
| 8 | -112.046 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 13.898 | 1.5 | 1.84666 / 23.82 | element 5, asphere |
| 11 | 9.227 | 7.2 | 1.618 / 63.39 | element 6 |
| 12 | -42.987 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -9.6988E-05 | -3.9027E-07 | -1.353E-08 |
| 10 | 0 | 5.3219E-06 | 3.2571E-08 | 1.8999E-09 |
| 12 | 0 | 7.2668E-05 | 3.8585E-08 | 6.1664E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Embodiment 30 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 30 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first value of d4 is printed as 3.771. With 33.771 the sum of d4 and d8 is 34.771 as at the
  other two positions.
- The radius of surface 2 is printed as 21.462. With the last two digits exchanged, 21.426, all
  three focal lengths follow within 0.01 % (0.7 % before) and the image stays in place.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0057 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
