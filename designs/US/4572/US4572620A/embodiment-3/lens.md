# Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4

- lens: US4572620A/embodiment-3
- source: US4572620A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.42 to 69.46
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements and
2 aspheric surfaces. The focal length is 12.42 to 69.46 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 14, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d32 |
|---|---|---|---|---|---|---|
| 1 | 12.42 | 1.4 | 0.78 | 28.387 | 2.842 | 6.537653 |
| 2 | 30 | 1.4 | 17.167 | 8.731 | 6.112 | 6.537109 |
| 3 | 69.46 | 1.4 | 26.562 | 4.199 | 1.248 | 6.538157 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.465 | 1.5 | 1.78472 / 25.68 | element 1 |
| 2 | 47.104 | 8.7 | 1.62299 / 58.14 | element 2 |
| 3 | -116.54 | 0.1 | air |  |
| 4 | 32.454 | 7 | 1.49216 / 57.5 | element 3, asphere |
| 5 | 154.1182 | d5 | air |  |
| 6 | 97.862 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 15.26 | 4.5 | air |  |
| 8 | -21.833 | 1 | 1.7725 / 49.66 | element 5 |
| 9 | 20.759 | 4.5 | 1.84666 / 23.88 | element 6 |
| 10 | -299.975 | d10 | air |  |
| 11 | -25.747 | 1.5 | 1.49216 / 57.5 | element 7 |
| 12 | 567.2072 | d12 | air |  |
| 13 | -183 | 3 | 1.62041 / 60.27 | element 8 |
| 14 | -34.708 | 0.1 | air |  |
| 15 | 197.059 | 4 | 1.617 / 62.79 | element 9 |
| 16 | -47.202 | 4 | air |  |
| 17 | 150.0626 | 3.54 | 1.49216 / 57.5 | element 10 |
| 18 | -93.0622 | 0.1 | air |  |
| 19 | 16.0266 | 6.5 | 1.49216 / 57.5 | element 11, asphere |
| 20 | infinity | 1.04 | air |  |
| 21 | -242.654 | 2.09 | 1.84666 / 23.88 | element 12 |
| 22 | 28.103 | 6.36 | air |  |
| 23 | 28.457 | 2.8 | 1.8061 / 40.95 | element 13 |
| 24 | 56.333 | 1.78 | air |  |
| 25 | 16.743 | 2 | 1.80518 / 25.43 | element 14 |
| 26 | 10.169 | 9 | air |  |
| 27 | 15.319 | 5 | 1.617 / 62.79 | element 15 |
| 28 | -141.112 | 0.26 | air |  |
| 29 | infinity | 3.1 | 1.51633 / 64.15 | filter or cover glass |
| 30 | infinity | 0.05 | air |  |
| 31 | infinity | 3.4 | 1.45875 / 67.8 | filter or cover glass |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.2996 | 1.7479E-06 | -1.049E-08 | 5.2281E-11 | -1.1883E-13 | 1.3471E-16 | -8.4657E-20 | 5.2212E-23 |
| 19 | -0.1208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.42 | mm | 0.0497 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 69.46 | mm | 0.278 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first aspheric term of the patent is a conic number p in which a sphere has p = 1. The conic
  constant K is p minus one.
- Aperture and image height: the text gives F/1.4 and 5.5 for the lenses of this invention together.
- At the longest focal length the edge of the F/1.4 beam goes 25 mm high through the aspheric
  surface 4, where its terms are large. There the outer rays miss the focus (0.5 mm); up to F/1.8
  the picture is sharp. The terms are kept as printed.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.33 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
