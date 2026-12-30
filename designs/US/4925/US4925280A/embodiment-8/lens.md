# Zoom lens, 6 elements, 9 to 54 mm, f/2.8

- lens: US4925280A/embodiment-8
- source: US4925280A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9 to 54 mm at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d7 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 3 | 36.707 | 13.35 | 27.15887 |
| 2 | 22 | 2.8 | 23.279 | 16.428 | 10.657 | 29.85191 |
| 3 | 54 | 2.8 | 39.443 | 0.264 | 11.5 | 29.00883 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.7173 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 20.8402 | 8.2852 | 1.60562 / 43.72 | element 2 |
| 3 | 408.8852 | d3 | air |  |
| 4 | -38.959 | 0.9992 | 1.883 / 40.78 | element 3 |
| 5 | 11.8044 | 4 | air | asphere |
| 6 | -32.6605 | 2.498 | 1.84666 / 23.78 | element 4, asphere |
| 7 | -17.3734 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 25.3584 | 1.0008 | 1.84666 / 23.78 | element 5 |
| 10 | 13.5803 | 0.5684 | air |  |
| 11 | 12.3385 | 7.2817 | 1.60311 / 60.7 | element 6 |
| 12 | -22.1828 | d12 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.089E-05 | 1.264E-06 | -2.2334E-08 |
| 6 | 0 | 8.4542E-05 | 1.1221E-06 | -3.1179E-09 |
| 12 | 0 | 6.7994E-05 | -3.142E-07 | 1.4652E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calculates with a thick plane parallel plate behind the lens, at the distance D4. Its
  data are in a picture and not in the text, so it is left out here. Without it the image has more
  spherical aberration than in the drawings of the patent.
- The patent writes the aspheric terms as E (4th power), F, G, H and I, without a conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
