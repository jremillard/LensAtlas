# Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65

- lens: US5257135A/embodiment-1
- source: US5257135A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 4.6 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 7 aspheric surfaces. The focal length is 36 to 102 mm at f/4.6 to 5.65. The table gives
3 positions.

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

| position | focal length | F-number | d4 | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 1.5 | 23.746 | 48.61 |
| 2 | 60.6 | 5.2 | 11.191 | 11.644 | 60.71431 |
| 3 | 102 | 5.65 | 23.087 | 1.5 | 70.8603 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1065.382 | 2.5 | 1.762 / 40.36 | element 1 |
| 2 | 46.461 | 2.2 | air | asphere |
| 3 | 36.078 | 6.3 | 1.6583 / 58.52 | element 2 |
| 4 | -69.949 | d4 | air |  |
| 5 | -42.412 | 1.5 | 1.7545 / 51.57 | element 3, asphere |
| 6 | 18.355 | 4.7 | air |  |
| 7 | 50.487 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 8 | -762.23 | d8 | air | asphere |
| 9 | infinity | 2.5 | air | stop |
| 10 | 15.99 | 6.5 | 1.618 / 63.39 | element 5, asphere |
| 11 | -72.84 | 5.45 | air |  |
| 12 | -37.494 | 4.7 | 1.84666 / 23.82 | element 6, asphere |
| 13 | 219.147 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.3544E-06 | 7.8484E-10 | 5.3597E-12 | 0 | 0 |
| 5 | 0 | 5.0819E-05 | -3.8338E-07 | 2.5316E-09 | -1.01E-11 | 2.52E-14 |
| 7 | 0 | -8.3211E-05 | 1.2892E-07 | -1.3908E-09 | -2.34E-11 | 4.95E-14 |
| 8 | 0 | -6.6437E-05 | 5.4445E-08 | -2.2886E-09 | -4.0326E-13 | 1.3579E-14 |
| 10 | 0 | -1.5813E-05 | 3.266E-08 | -1.6036E-09 | 1.0807E-11 | -2.9497E-14 |
| 12 | 0 | 6.3377E-05 | -5.3618E-08 | -1.0424E-09 | 0 | 0 |
| 13 | 0 | 1.1598E-04 | 2.7162E-07 | 1.2312E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0073 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
