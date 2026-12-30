# Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4

- lens: US4572620A/embodiment-1
- source: US4572620A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.42 to 69.46
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements and
1 aspheric surface. The focal length is 12.42 to 69.46 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d13 | d33 |
|---|---|---|---|---|---|---|
| 1 | 12.42 | 1.4 | 1.353 | 28.431 | 2.877 | 6.537748 |
| 2 | 30 | 1.4 | 17.74 | 8.774 | 6.147 | 6.537549 |
| 3 | 69.46 | 1.4 | 27.135 | 4.242 | 1.284 | 6.537711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.4077 | 1.5 | 1.78472 / 25.68 | element 1 |
| 2 | 48.4737 | 1 | air |  |
| 3 | 49.3624 | 9.3 | 1.62041 / 60.27 | element 2 |
| 4 | -111.7425 | 0.1 | air |  |
| 5 | 36.1884 | 6.4 | 1.6968 / 55.52 | element 3 |
| 6 | 82.5047 | d6 | air |  |
| 7 | 97.862 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 15.26 | 4.5 | air |  |
| 9 | -21.833 | 1 | 1.7725 / 49.66 | element 5 |
| 10 | 20.759 | 4.5 | 1.84666 / 23.88 | element 6 |
| 11 | -299.975 | d11 | air |  |
| 12 | -31.021 | 1.5 | 1.62041 / 60.27 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | -183 | 3 | 1.62041 / 60.27 | element 8 |
| 15 | -34.708 | 0.1 | air |  |
| 16 | 197.059 | 4 | 1.617 / 62.79 | element 9 |
| 17 | -47.202 | 4 | air |  |
| 18 | 150.0626 | 3.54 | 1.49216 / 57.5 | element 10 |
| 19 | -93.0622 | 0.1 | air |  |
| 20 | 16.0266 | 6.5 | 1.49216 / 57.5 | element 11, asphere |
| 21 | infinity | 1.04 | air |  |
| 22 | -242.654 | 2.09 | 1.84666 / 23.88 | element 12 |
| 23 | 28.103 | 6.36 | air |  |
| 24 | 28.457 | 2.8 | 1.8061 / 40.95 | element 13 |
| 25 | 56.333 | 1.78 | air |  |
| 26 | 16.743 | 2 | 1.80518 / 25.43 | element 14 |
| 27 | 10.169 | 9 | air |  |
| 28 | 15.319 | 5 | 1.617 / 62.79 | element 15 |
| 29 | -141.112 | 0.26 | air |  |
| 30 | infinity | 3.1 | 1.51633 / 64.15 | filter or cover glass |
| 31 | infinity | 0.05 | air |  |
| 32 | infinity | 3.4 | 1.45875 / 67.8 | filter or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 20 | -0.1208 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.42 | mm | 0.0497 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 69.46 | mm | 0.278 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first aspheric term of the patent is a conic number p in which a sphere has p = 1. The conic
  constant K is p minus one.
- Aperture and image height: the text gives F/1.4 and 5.5 for the lenses of this invention together.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
