# Zoom projection lens, 11 elements, 20.55 to 20.51 mm, f/1.75

- lens: US7190528B2/embodiment-3
- source: US7190528B2
- example: Numerical Embodiment 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 20.515 to 32.05
- f_number: 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 11 elements and 4 aspheric surfaces. The focal length is 20.55 to 20.51 mm at f/1.75. The
last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | d6 | d8 | d10 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.55 | infinity | 1.75 | 0.80742 | 18.54472 | 11.0283 | 12.62326 | 0.7 | 9.11249 |
| 2 | 26.046 | infinity | not given | 0.80742 | 7.91422 | 7.76763 | 16.8083 | 10.40612 | 9.11249 |
| 3 | 32.05 | infinity | not given | 0.80742 | 1.08868 | 0.7 | 21.91464 | 19.19295 | 9.11249 |
| 4 | 20.559 | 7200 | 1.75 | 0.85347 | 18.54472 | 11.0283 | 12.62326 | 0.7 | 9.11249 |
| 5 | 20.536 | 1700 | 1.75 | 0.99998 | 18.54472 | 11.0283 | 12.62326 | 0.7 | 9.11249 |
| 6 | 20.515 | 1000 | 1.75 | 1.13112 | 18.54472 | 11.0283 | 12.62326 | 0.7 | 9.11249 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40 | 2 | 1.746398 / 27.8 | element 1 |
| 2 | 20.84646 | 6.48 | air |  |
| 3 | 79.11466 | 2.5 | 1.531987 / 55.8 | element 2, asphere |
| 4 | 27.49184 | 11.88 | air | asphere |
| 5 | -24.51906 | 1.65 | 1.488976 / 70.2 | element 3 |
| 6 | -159.56948 | d6 | air |  |
| 7 | -217.26019 | 4.27 | 1.753999 / 35.3 | element 4 |
| 8 | -39.16574 | d8 | air |  |
| 9 | 41.46397 | 3.46 | 1.753999 / 35.3 | element 5 |
| 10 | 173.59183 | d10 | air |  |
| 11 | 68.77912 | 3.78 | 1.775817 / 49.6 | element 6 |
| 12 | -68.77912 | 1.3 | 1.854159 / 23.8 | element 7 |
| 13 | -370.86456 | 8.29 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -20.61697 | 1.15 | 1.746398 / 27.8 | element 8 |
| 16 | 75.84888 | 2.61 | air |  |
| 17 | 51.47248 | 8.84 | 1.498306 / 81.5 | element 9 |
| 18 | -24.57231 | 0.99 | air |  |
| 19 | -154.65491 | 3.94 | 1.531987 / 55.8 | element 10, asphere |
| 20 | -48.21169 | d20 | air | asphere |
| 21 | 49.63966 | 5.97 | 1.488976 / 70.2 | element 11 |
| 22 | -97.49254 | 1.73 | air |  |
| 23 | infinity | 29.2 | 1.518052 / 64.1 | glass block or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.39002E-05 | -7.85335E-08 | 2.8284E-10 | -5.10385E-13 | 4.8267E-16 |
| 4 | 0.82 | 9.67314E-06 | -9.28713E-08 | 1.78722E-10 | -1.30937E-13 | -4.7643E-16 |
| 19 | 0 | -1.84241E-05 | -2.5206E-08 | 1.57386E-11 | -5.29428E-14 | 8.63637E-16 |
| 20 | 4.58709 | -2.79208E-06 | -1.71898E-08 | 1.27531E-10 | -3.76035E-13 | 1.37862E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.55 | mm | 0.0822 | printed | Numerical Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.11249 | mm | 0.1233 | printed | Numerical Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.11249 | mm | 0.1562753679 | printed | Numerical Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 32.05 | mm | 0.128 | printed | Numerical Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.11249 | mm | 0.1923 | printed | Numerical Embodiment 3 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 9.11249 | mm | 0.1233552844 | printed | Numerical Embodiment 3 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 9.11249 | mm | 0.123214467 | printed | Numerical Embodiment 3 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 9.11249 | mm | 0.1230886948 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the zoom positions with an object at infinity. Positions 4 to 6 are the wide
  end with the printed focus settings (space d6) for objects at 7.2, 1.7 and 1.0 m.
- The text gives the F-number 1.75 for all embodiments, without naming the zoom position; it is used
  for the wide end. The field is not given.
- US7403339B2 and US7576923B2 print the same three tables.
- The middle focal length is printed as 25.40, as in embodiment 2, but the printed spaces give 26.05
  with the image exactly in place. The calculated one is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
