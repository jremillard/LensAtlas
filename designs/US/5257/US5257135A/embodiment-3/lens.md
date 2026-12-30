# Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65

- lens: US5257135A/embodiment-3
- source: US5257135A
- example: Embodiment 3 in text.md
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
elements and 9 aspheric surfaces. The focal length is 36 to 102 mm at f/4.6 to 5.65. The table gives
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
| 1 | 36 | 4.6 | 0.95 | 21.587 | 47.63895 |
| 2 | 60.6 | 5.2 | 12.246 | 11.033 | 58.19131 |
| 3 | 102 | 5.65 | 23.835 | 1.5 | 67.7222 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2186.987 | 1.528 | 1.7856 / 42.81 | element 1 |
| 2 | 31.123 | 0.966 | air | asphere |
| 3 | 24.393 | 6.183 | 1.6425 / 58.04 | element 2, asphere |
| 4 | -59.821 | d4 | air | asphere |
| 5 | -91.063 | 1.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 14.604 | 4.7 | air |  |
| 7 | 40.291 | 2.603 | 1.70055 / 27.58 | element 4, asphere |
| 8 | 639.492 | d8 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 16.912 | 5.233 | 1.618 / 63.39 | element 5, asphere |
| 11 | -58.011 | 5.717 | air |  |
| 12 | -52.884 | 6.087 | 1.84666 / 23.82 | element 6, asphere |
| 13 | 105.345 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.9005E-06 | 4.0223E-09 | -8.3837E-11 | 0 | 0 |
| 3 | 0 | -1.5797E-06 | -7.6416E-10 | -5.7177E-11 | 0 | 0 |
| 4 | 0 | -2.2329E-06 | 1.7361E-08 | -5.5543E-12 | 0 | 0 |
| 5 | 0 | 1.6382E-05 | -3.1417E-07 | 2.1757E-09 | -1.01E-11 | 2.52E-14 |
| 7 | 0 | -5.7908E-05 | 3.8554E-07 | 1.0642E-09 | -2.34E-11 | 4.95E-14 |
| 8 | 0 | -7.3171E-05 | 2.7232E-07 | -1.2718E-09 | -6.0352E-13 | -2.1775E-14 |
| 10 | 0 | -1.5354E-05 | 2.8167E-08 | -1.681E-09 | 1.2133E-11 | -3.6572E-14 |
| 12 | 0 | 2.3886E-05 | 6.4483E-08 | -1.3893E-10 | 0 | 0 |
| 13 | 0 | 7.8663E-05 | 2.0154E-07 | 1.7815E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
