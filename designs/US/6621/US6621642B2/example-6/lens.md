# Zoom lens, 5 elements, 3.1 to 8.9 mm, f/1.94 to 4.1

- lens: US6621642B2/example-6
- source: US6621642B2
- example: Example 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.1 to 8.9
- f_number: 1.94 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 5 elements and 6
aspheric surfaces. The focal length is 3.1 to 8.9 mm at f/1.94 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 3.1 | 1.94 | 8.32 | 0.8 | 0.2491226 |
| 2 | 6.2 | 3.08 | 2.86 | 3.45 | 0.2772815 |
| 3 | 8.9 | 4.1 | 1.205 | 5.849 | 0.2413087 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.946 | 1.027 | 1.522 / 52.2 | element 1, asphere |
| 2 | 4.831 | d2 | air | asphere |
| 3 | 4.255 | 6 | 1.77188 / 42.31 | element 2, asphere |
| 4 | -4.003 | 1 | 1.84506 / 23.66 | element 3 |
| 5 | -23.215 | 0.2 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | 4.579 | 1.029 | 1.522 / 52.2 | element 4, asphere |
| 8 | 6.909 | 0.249 | air | asphere |
| 9 | infinity | 2.2 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.5135E-03 | -1.6331E-04 | 3.6714E-06 | -3.0627E-08 |
| 2 | 0 | 1.4769E-03 | 2.8048E-04 | -3.9132E-05 | 1.2947E-06 |
| 3 | 0 | -1.5278E-03 | 5.5644E-05 | -5.8102E-06 | -2.9753E-07 |
| 5 | 0 | -3.9872E-04 | 4.6257E-03 | -3.0957E-03 | 2.2852E-04 |
| 7 | 0 | -5.177E-03 | -2.2711E-03 | 3.5648E-04 | -2.4612E-05 |
| 8 | 0 | 2.4581E-03 | -5.4894E-03 | 8.4949E-04 | -4.8582E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.1 | mm | 0.051 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 6.2 | mm | 0.051 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 8.9 | mm | 0.051 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths with one decimal only.
- The last two surfaces are a plane-parallel plate in front of the image sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
