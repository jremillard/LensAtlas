# Zoom lens, 6 elements, 9 to 45 mm, f/2.8

- lens: US4925280A/embodiment-7
- source: US4925280A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 45
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6 elements
and 3 aspheric surfaces. The focal length is 9 to 45 mm at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 3 | 35.597 | 10.009 | 23.40666 |
| 2 | 20.1 | 2.8 | 22.395 | 16.201 | 8.583 | 24.83231 |
| 3 | 45 | 2.8 | 38.333 | 0.264 | 10.251 | 23.16456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.1285 | 1.9963 | 1.80518 / 25.43 | element 1 |
| 2 | 23.8895 | 1.205 | air |  |
| 3 | 24.8925 | 8.4931 | 1.60729 / 49.19 | element 2 |
| 4 | -245.3084 | d4 | air |  |
| 5 | -29.3545 | 0.9996 | 1.883 / 40.78 | element 3 |
| 6 | 13.0831 | 3.9999 | air | asphere |
| 7 | -33.062 | 2.504 | 1.84666 / 23.78 | element 4, asphere |
| 8 | -15.972 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 25.6429 | 1.0005 | 1.84666 / 23.78 | element 5 |
| 11 | 13.0468 | 0.5685 | air |  |
| 12 | 10.4277 | 7.9323 | 1.60311 / 60.7 | element 6 |
| 13 | -23.4265 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 7.1072E-05 | -8.7817E-08 | -9.2266E-09 |
| 7 | 0 | 9.3807E-05 | 3.3311E-07 | 1.0208E-09 |
| 13 | 0 | 1.3354E-04 | -2.8718E-07 | 5.0394E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 20.1 | mm | 0.0804 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calculates with a thick plane parallel plate behind the lens, at the distance D4. Its
  data are in a picture and not in the text, so it is left out here. Without it the image has more
  spherical aberration than in the drawings of the patent.
- The patent writes the aspheric terms as E (4th power), F, G, H and I, without a conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
