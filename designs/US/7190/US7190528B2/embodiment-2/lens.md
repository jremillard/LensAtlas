# Zoom projection lens, 11 elements, 20.55 to 20.53 mm, f/1.75

- lens: US7190528B2/embodiment-2
- source: US7190528B2
- example: Numerical Embodiment 2 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 20.535 to 32.05
- f_number: 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 11 elements and 4 aspheric surfaces. The focal length is 20.55 to 20.53 mm at f/1.75. The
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

| position | focal length | object distance | F-number | d6 | d8 | d10 | d14 | d16 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.55 | infinity | 1.75 | 0.95738 | 11.45649 | 15.98133 | 11.55478 | 2.7149 | 0.5 | 0.7 | 9.0925 |
| 2 | 25.4 | infinity | not given | 0.95738 | 4.34484 | 10.36014 | 16.97503 | 2.33827 | 0.89124 | 7.99798 | 9.0925 |
| 3 | 32.05 | infinity | not given | 0.95738 | 1.15096 | 0.81918 | 21.67997 | 0.7 | 2.17917 | 16.37823 | 9.0925 |
| 4 | 20.571 | 7200 | 1.75 | 1.00144 | 11.45649 | 15.98133 | 11.55478 | 2.7149 | 0.5 | 0.7 | 9.0925 |
| 5 | 20.552 | 1700 | 1.75 | 1.14156 | 11.45649 | 15.98133 | 11.55478 | 2.7149 | 0.5 | 0.7 | 9.0925 |
| 6 | 20.535 | 1000 | 1.75 | 1.26685 | 11.45649 | 15.98133 | 11.55478 | 2.7149 | 0.5 | 0.7 | 9.0925 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.50919 | 2.3 | 1.746398 / 27.8 | element 1 |
| 2 | 20.37389 | 7.11 | air |  |
| 3 | 77.78855 | 2.5 | 1.531987 / 55.8 | element 2, asphere |
| 4 | 25.91731 | 12.81 | air | asphere |
| 5 | -23.44651 | 1.65 | 1.488976 / 70.2 | element 3 |
| 6 | -125.97711 | d6 | air |  |
| 7 | -137.07615 | 4.78 | 1.753999 / 35.3 | element 4 |
| 8 | -37.54786 | d8 | air |  |
| 9 | 42.84232 | 3.94 | 1.753999 / 35.3 | element 5 |
| 10 | 253.00296 | d10 | air |  |
| 11 | 61.97277 | 3.94 | 1.775817 / 49.6 | element 6 |
| 12 | -61.97277 | 1.3 | 1.854159 / 23.8 | element 7 |
| 13 | -769.9832 | 9.03 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -20.24381 | 1.15 | 1.746398 / 27.8 | element 8 |
| 16 | 90.95572 | d16 | air |  |
| 17 | 59.99538 | 8.73 | 1.488976 / 70.2 | element 9 |
| 18 | -22.65899 | d18 | air |  |
| 19 | -192.36222 | 3.11 | 1.531987 / 55.8 | element 10, asphere |
| 20 | -61.14919 | d20 | air | asphere |
| 21 | 47.53963 | 6.61 | 1.488976 / 70.2 | element 11 |
| 22 | -73.61163 | 1.73 | air |  |
| 23 | infinity | 29.2 | 1.518052 / 64.1 | glass block or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.28124E-05 | -7.7202E-08 | 2.85372E-10 | -4.53387E-13 | 3.05335E-16 |
| 4 | 0.468172 | 9.02544E-06 | -9.78557E-08 | 2.10056E-10 | -3.42224E-14 | -8.15677E-16 |
| 19 | 0 | -2.167E-05 | -4.51762E-08 | 6.62042E-12 | -1.35685E-13 | 1.35733E-15 |
| 20 | 8.57459 | -6.94481E-06 | -3.15546E-08 | 7.68963E-11 | -2.39733E-13 | 1.43474E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.55 | mm | 0.0822 | printed | Numerical Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.0925 | mm | 0.1233 | printed | Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25.4 | mm | 0.102 | printed | Numerical Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.0925 | mm | 0.1524 | printed | Numerical Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 32.05 | mm | 0.128 | printed | Numerical Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 9.0925 | mm | 0.1923 | printed | Numerical Embodiment 2 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 9.0925 | mm | 0.1234264182 | printed | Numerical Embodiment 2 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 9.0925 | mm | 0.1233116596 | printed | Numerical Embodiment 2 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 9.0925 | mm | 0.1232092274 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the zoom positions with an object at infinity. Positions 4 to 6 are the wide
  end with the printed focus settings (space d6) for objects at 7.2, 1.7 and 1.0 m.
- The text gives the F-number 1.75 for all embodiments, without naming the zoom position; it is used
  for the wide end. The field is not given.
- US7403339B2 and US7576923B2 print the same three tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
