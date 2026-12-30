# Composite camera lens with relay, 15 elements, -4.9737 mm, f/2.2

- lens: US6392820B1/embodiment-4
- source: US6392820B1
- example: Embodiment 4, table 4, in text.md
- type: composite camera lens with relay
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.9737
- f_number: 2.2
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: AI

## Description

A composite camera lens with relay by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical
system of a composite camera". It has 15 elements and 2 aspheric surfaces. The focal length is
-4.9737 mm, with a half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter 2.261.
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.849 | 3.07 | 1.51633 / 64.1 | element 1 |
| 2 | -206.849 | 0.1 | air |  |
| 3 | 112.397 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 17.827 | 6.44 | air |  |
| 5 | 435.054 | 1.4 | 1.6968 / 55.5 | element 3 |
| 6 | 36.456 | 0.7 | air |  |
| 7 | 25.758 | 4.5 | 1.80518 / 25.4 | element 4 |
| 8 | 116.421 | 22.39 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 58.125 | 2.57 | 1.70154 / 41.2 | element 5 |
| 11 | -58.125 | 1.46 | air |  |
| 12 | 15.35 | 2.79 | 1.6968 / 55.5 | element 6 |
| 13 | 58.481 | 0.55 | air |  |
| 14 | -123.305 | 5.5 | 1.80518 / 25.4 | element 7 |
| 15 | 14.523 | 5.54 | air |  |
| 16 | 256.227 | 2.8 | 1.713 / 53.9 | element 8 |
| 17 | -23.537 | 32.09 | air |  |
| 18 | 32.451 | 11.7 | 1.51633 / 64.1 | element 9, asphere |
| 19 | -32.451 | 65.8 | air | asphere |
| 20 | 11.525 | 1.65 | 1.6968 / 55.5 | element 10 |
| 21 | 280 | 0.1 | air |  |
| 22 | 5.83 | 2.03 | 1.6968 / 55.5 | element 11 |
| 23 | 42.52 | 0.8 | air |  |
| 24 | 505.7 | 1.05 | 1.80518 / 25.4 | element 12 |
| 25 | 3.752 | 1 | air |  |
| 26 | infinity | 0.92 | air |  |
| 27 | -4.624 | 1 | 1.5927 / 35.3 | element 13 |
| 28 | 336.653 | 2.03 | 1.883 / 40.8 | element 14 |
| 29 | -7.871 | 0.1 | air |  |
| 30 | 14.372 | 1.57 | 1.804 / 46.6 | element 15 |
| 31 | -33.385 | 1.54 | air |  |
| 32 | infinity | 4.16 | 1.51633 / 64.1 | plate in front of the image sensor |
| 33 | infinity | 0.5 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.1 | plate in front of the image sensor |
| 35 | infinity | 2.042053 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 18 | 0 | -7.242E-06 |
| 19 | 0 | 7.242E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_photo | focal length of the photographing lens alone | surfaces 1 to 17 | 23.03 | mm | 0.07 | printed | f_1 in table 4 in text.md |
| bf_photo | paraxial image of the photographing lens behind surface 17 | object at infinity | 32.09 | mm | 0.1 | printed | f_B1 in table 4 in text.md |
| f_relay | focal length of the relay lens alone | surfaces 20 to 31 | 13.19 | mm | 0.05 | printed | f_2 in table 4 in text.md |
| m_relay | magnification of the relay lens | surfaces 20 to 31, for the picture that the film lens and the condenser make | -0.189 |  | 0.001 | printed | m in table 4 in text.md |
| bf_relay | image distance behind the relay lens, with the plates replaced by air | behind surface 31 | 7.32 | mm | 0.012 | printed | f_B2 in table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers of the surfaces here also count the two diaphragms.
- The film lens forms its image 32.09 mm behind surface 17, at the condenser lens. The condenser and
  the relay lens make a smaller, upright picture of it on an image sensor.
- The text prints "F_NO = 1:35" for this embodiment, a misprint of 1:3.5 as in the other five.
- The patent prints F/3.5 for the film lens and an effective F-number of 2.2 for the relay lens. The
  relay lens makes the picture so much smaller that light at F/3.5 would reach the sensor at about
  F/0.6, so the relay lens sets the limit. The entrance pupil here is the focal length divided by
  2.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
