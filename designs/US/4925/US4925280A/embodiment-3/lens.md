# Zoom lens, 8 elements, 9 to 54 mm, f/1.5

- lens: US4925280A/embodiment-3
- source: US4925280A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 54
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 4 aspheric surfaces. The focal length is 9 to 54 mm at f/1.5. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 9 | 1.5 | 3 | 32.981 | 4.685 | 21.42207 |
| 2 | 22 | 1.5 | 19.853 | 16.128 | 1.431 | 24.67602 |
| 3 | 54 | 1.5 | 33.785 | 2.196 | 2.331 | 23.77632 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.5471 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 29.0894 | 8.4995 | 1.60311 / 60.7 | element 2 |
| 3 | 96.5913 | 0.1348 | air |  |
| 4 | 37.889 | 4.8 | 1.70154 / 41.24 | element 3 |
| 5 | 188.7687 | d5 | air |  |
| 6 | -28.1499 | 0.7 | 1.883 / 40.78 | element 4 |
| 7 | 11.3471 | 4.9883 | air | asphere |
| 8 | -42.3154 | 2 | 1.84666 / 23.78 | element 5, asphere |
| 9 | -19.6032 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 22.4986 | 4.2 | 1.7495 / 35.27 | element 6 |
| 12 | -62.8512 | 5.3368 | air |  |
| 13 | -16.2141 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 45.5717 | 0.5731 | air | asphere |
| 15 | 18.4373 | 6.5 | 1.60311 / 60.7 | element 8 |
| 16 | -13.0827 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.443E-04 | 1.3165E-06 | -1.5799E-08 | 0 | 0 |
| 8 | 0 | 2.6998E-05 | 5.47E-07 | -3.4881E-10 | 0 | 0 |
| 14 | 0 | 0 | 0 | -4.6725E-09 | -5.8777E-11 | 4.1227E-13 |
| 16 | 0 | 1.377E-04 | 1E-07 | 5.8833E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calculates with a thick plane parallel plate behind the lens, at the distance D4. Its
  data are in a picture and not in the text, so it is left out here. Without it the image has more
  spherical aberration than in the drawings of the patent.
- The patent writes the aspheric terms as E (4th power), F, G, H and I, without a conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
