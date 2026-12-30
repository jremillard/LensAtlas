# Zoom projection lens, 11 elements, 20.54 to 32.05 mm, f/1.75

- lens: US7190528B2/embodiment-1
- source: US7190528B2
- example: Numerical Embodiment 1 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 20.521 to 32.05
- f_number: 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 11 elements and 4 aspheric surfaces. The focal length is 20.54 to 32.05 mm at f/1.75. The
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

| position | focal length | object distance | F-number | d6 | d8 | d10 | d14 | d16 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.54 | infinity | 1.75 | 0.83134 | 14.00949 | 14.45606 | 12.9096 | 2.08219 | 0.70536 | 9.1042 |
| 2 | 25.47 | infinity | not given | 0.83134 | 5.70622 | 9.48876 | 18.33358 | 1.85866 | 8.77547 | 9.1042 |
| 3 | 32.05 | infinity | not given | 0.83134 | 1.22241 | 0.7 | 23.89794 | 0.7 | 17.64233 | 9.1042 |
| 4 | 20.555 | 7200 | 1.75 | 0.8734 | 14.00949 | 14.45606 | 12.9096 | 2.08219 | 0.70536 | 9.1042 |
| 5 | 20.537 | 1700 | 1.75 | 1.00731 | 14.00949 | 14.45606 | 12.9096 | 2.08219 | 0.70536 | 9.1042 |
| 6 | 20.521 | 1000 | 1.75 | 1.12726 | 14.00949 | 14.45606 | 12.9096 | 2.08219 | 0.70536 | 9.1042 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.00375 | 2 | 1.746398 / 27.8 | element 1 |
| 2 | 20.08345 | 7.11 | air |  |
| 3 | 84.78046 | 2.5 | 1.531987 / 55.8 | element 2, asphere |
| 4 | 26.83627 | 12.17 | air | asphere |
| 5 | -23.27356 | 1.65 | 1.488976 / 70.2 | element 3 |
| 6 | -101.45165 | d6 | air |  |
| 7 | -168.29559 | 4.5 | 1.753999 / 35.3 | element 4 |
| 8 | -37.25336 | d8 | air |  |
| 9 | 42.9031 | 3.85 | 1.753999 / 35.3 | element 5 |
| 10 | 252.62854 | d10 | air |  |
| 11 | 64.85383 | 3.8 | 1.775817 / 49.6 | element 6 |
| 12 | -64.85383 | 1.3 | 1.854159 / 23.8 | element 7 |
| 13 | -2109.01157 | 8.8 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -20.24525 | 1.15 | 1.746398 / 27.8 | element 8 |
| 16 | 88.78303 | d16 | air |  |
| 17 | 56.01143 | 8.6 | 1.488976 / 70.2 | element 9 |
| 18 | -23.65127 | 0.5 | air |  |
| 19 | -182.59351 | 3.55 | 1.531987 / 55.8 | element 10, asphere |
| 20 | -50.51247 | d20 | air | asphere |
| 21 | 48.32359 | 6.35 | 1.488976 / 70.2 | element 11 |
| 22 | -78.90134 | 1.73 | air |  |
| 23 | infinity | 29.2 | 1.518052 / 64.1 | glass block or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.03893E-05 | -6.28981E-08 | 2.15774E-10 | -2.68827E-13 | 7.52135E-17 |
| 4 | 0 | 9.2681E-06 | -7.92267E-08 | 1.70009E-10 | 3.77076E-14 | -9.28005E-16 |
| 19 | 0 | -1.74477E-05 | -2.15534E-08 | -2.18198E-11 | 1.3202E-13 | 9.24183E-16 |
| 20 | 0 | -7.76948E-06 | -1.76136E-08 | 3.25435E-11 | -7.54099E-14 | 1.10428E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.54 | mm | 0.0822 | printed | Numerical Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1042 | mm | 0.12324 | printed | Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.47 | mm | 0.102 | printed | Numerical Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.1042 | mm | 0.15282 | printed | Numerical Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 32.05 | mm | 0.128 | printed | Numerical Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.1042 | mm | 0.1923 | printed | Numerical Embodiment 1 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 9.1042 | mm | 0.1233316482 | printed | Numerical Embodiment 1 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 9.1042 | mm | 0.1232221218 | printed | Numerical Embodiment 1 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 9.1042 | mm | 0.1231241784 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the zoom positions with an object at infinity. Positions 4 to 6 are the wide
  end with the printed focus settings (space d6) for objects at 7.2, 1.7 and 1.0 m.
- The text gives the F-number 1.75 for all embodiments, without naming the zoom position; it is used
  for the wide end. The field is not given.
- US7403339B2 and US7576923B2 print the same three tables.
- Radius of surface 13: the patent prints +2109.01157, used is -2109.01157. Only with the minus sign
  the image stays in place over the zoom range and the three focal lengths come out. Embodiments 2
  and 3 have a negative radius there too.
- Thickness d13 is not printed in embodiment 1. Used is 8.80; it was calculated from the printed
  focal lengths and the image distance of 9.1042.
- The table was read by an AI from the text of the patent and traced before it was taken.
