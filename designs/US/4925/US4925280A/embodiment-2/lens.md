# Zoom lens, 8 elements, 8 to 48 mm, f/2

- lens: US4925280A/embodiment-2
- source: US4925280A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 48
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 8 to 48 mm at f/2. The table gives 3 positions.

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
| 1 | 8 | 2 | 2.919 | 31.225 | 3.38 | 20.61019 |
| 2 | 19.6 | 2 | 20.311 | 13.833 | 1.028 | 22.96204 |
| 3 | 48 | 2 | 33.684 | 0.461 | 2.486 | 21.50396 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.1796 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 38.6937 | 8.4799 | 1.60738 / 56.81 | element 2 |
| 3 | -324.538 | 0.1348 | air |  |
| 4 | 33.6224 | 4.4969 | 1.70154 / 41.24 | element 3 |
| 5 | 83.9146 | d5 | air |  |
| 6 | -29.7705 | 0.9993 | 1.60311 / 60.7 | element 4 |
| 7 | 9.2021 | 10.7439 | air | asphere |
| 8 | -36.9407 | 1.5214 | 1.84666 / 23.78 | element 5 |
| 9 | -27.3789 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 23.8062 | 2.4523 | 1.7495 / 35.27 | element 6 |
| 12 | -237.6984 | 8.6644 | air |  |
| 13 | -12.2633 | 0.7081 | 1.84666 / 23.78 | element 7, asphere |
| 14 | -153.3824 | 0.5697 | air |  |
| 15 | 20.6467 | 3.7184 | 1.6031 / 60.7 | element 8 |
| 16 | -10.832 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -2.55E-04 | 8.9987E-07 | -3.8912E-08 |
| 13 | 0 | 5.005E-06 | 1.0923E-06 | 1.1184E-08 |
| 16 | 0 | 2.0324E-04 | 1.0271E-06 | 3.1161E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calculates with a thick plane parallel plate behind the lens, at the distance D4. Its
  data are in a picture and not in the text, so it is left out here. Without it the image has more
  spherical aberration than in the drawings of the patent.
- The patent writes the aspheric terms as E (4th power), F, G, H and I, without a conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
