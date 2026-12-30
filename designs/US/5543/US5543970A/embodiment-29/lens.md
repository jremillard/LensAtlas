# Zoom lens, 6 elements, 9.25 to 52.5 mm, f/1.85 to 2.15

- lens: US5543970A/embodiment-29
- source: US5543970A
- example: Embodiment 29 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.85 to 2.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 4 aspheric surfaces. The focal length is 9.25 to 52.5 mm at f/1.85 to 2.15. The table gives 3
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
| 1 | 52.5 | 2.15 | 32.862 | 1 | 8 | 5 | 18.9797 |
| 2 | 19 | 2.09 | 15.888 | 17.974 | 5.374 | 7.626 | 18.98201 |
| 3 | 9.25 | 1.85 | 2 | 31.862 | 7.742 | 5.258 | 18.98232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.726 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 23.835 | 1.4 | air |  |
| 3 | 22.918 | 4.9 | 1.713 / 53.93 | element 2, asphere |
| 4 | 310.575 | d4 | air |  |
| 5 | -62.106 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.453 | 4.8 | air |  |
| 7 | -91.081 | 2 | 1.84666 / 23.82 | element 4 |
| 8 | -25.168 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 31.312 | 7.7 | 1.618 / 63.39 | element 5, asphere |
| 11 | -10.261 | 1.8 | 1.84666 / 23.82 | element 6 |
| 12 | -16.184 | d12 | air | asphere |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.3788E-06 | -7.9448E-09 | 9.0446E-12 |
| 8 | 0 | -9.7959E-05 | -1.5249E-07 | -1.5824E-08 |
| 10 | 0 | -5.4581E-05 | 4.2702E-08 | -5.0586E-09 |
| 12 | 0 | -3.787E-06 | -7.2498E-08 | -1.1686E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Embodiment 29 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 29 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 3 is printed as 2.918; with 22.918 all three focal lengths follow within
  0.01 % and the image stays in place.
- The A8 term of surface 10 is printed as -0.50586 x 10^-6; the lens is only sharp with 10^-8.
- The last term of surface 12 is labeled A6 a second time; it is A8.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0083 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
