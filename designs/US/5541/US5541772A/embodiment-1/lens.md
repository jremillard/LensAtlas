# Zoom lens, 5 elements, 38.446 to 67 mm, f/5.67 to 7.41

- lens: US5541772A/embodiment-1
- source: US5541772A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.446 to 67
- f_number: 5.67 to 7.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Industrial Technology Research Institute from the patent "Camera zoom lens". It has 5
elements and 3 aspheric surfaces. The focal length is 38.446 to 67 mm at f/5.67 to 7.41. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 |
|---|---|---|---|---|
| 1 | 38.446 | 5.67 | 13.1242 | 12.15442 |
| 2 | 51.73 | 7.18 | 7.4559 | 26.91866 |
| 3 | 67 | 7.41 | 3.7993 | 43.69525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.3341 | 1.4515 | 1.7552 / 27.5 | element 1 |
| 2 | -45.4862 | 2.9899 | air |  |
| 3 | 10.59608 | 3 | 1.585 / 30 | element 2, asphere |
| 4 | 9.2175 | 0.674 | air |  |
| 5 | 15.1156 | 3.4 | 1.491 / 57.1 | element 3, asphere |
| 6 | -16.7952 | d6 | air |  |
| 7 | -62.8335 | 3.446 | 1.491 / 57.1 | element 4 |
| 8 | -18.47548 | 3.5232 | air | asphere |
| 9 | -11.2346 | 1.4 | 1.62299 / 58.2 | element 5 |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.254308 | -4.00824E-05 | -5.17054E-07 | -3.50451E-08 | -6.26103E-11 |
| 5 | -0.028111 | 2.14148E-05 | 5.83767E-07 | 1.04688E-07 | -1.72681E-11 |
| 8 | 1.968217 | -5.71816E-06 | 4.30591E-07 | -8.20702E-09 | 5.38013E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 51.73 | mm | 0.48 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67 | mm | 0.83 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The focal lengths are 0.7 to 1.1 % longer than printed.
- For the shortest position the patent prints 36.5 mm. The table gives 38.45 mm with the printed
  space d6 = 13.1242 (13.12423 in the lens table), so that printed value is doubtful and is not
  compared.
- The heading prints f/5.6 for the short end, the table f/5.67.
- The table was read by an AI from the text of the patent and traced before it was taken.
