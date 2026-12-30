# Zoom lens, 5 elements, 36.5 to 67 mm, f/6.08 to 11.1667

- lens: US5541772A/embodiment-2
- source: US5541772A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 67
- f_number: 6.08 to 11.1667
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Industrial Technology Research Institute from the patent "Camera zoom lens". It has 5
elements and 2 aspheric surfaces. The focal length is 36.5 to 67 mm at f/6.08 to 11.1667. The table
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
| 1 | 36.5 | 6.08 | 12.4384 | 11.45157 |
| 2 | 47.1 | 7.85 | 8.0138 | 22.62072 |
| 3 | 67 | 11.1667 | 3.4885 | 43.68182 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.28965 | 1.4 | 1.7552 / 27.5 | element 1 |
| 2 | -60.33899 | 3.01137 | air |  |
| 3 | 9.06238 | 3 | 1.5855 / 30.0256 | element 2 |
| 4 | 7.90708 | 0.468163 | air |  |
| 5 | 10.94986 | 3.330207 | 1.491 / 57.1744 | element 3, asphere |
| 6 | -19.75281 | d6 | air |  |
| 7 | -68.87535 | 3.189951 | 1.491 / 57.1744 | element 4 |
| 8 | -17.8818 | 3.285764 | air | asphere |
| 9 | -10.29119 | 1.4 | 1.62299 / 58.2 | element 5 |
| 10 | infinity | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.906256 | -1.47693E-05 | -7.99892E-06 | 7.87144E-07 | -3.07359E-08 |
| 8 | 2.407465 | -5.3135E-06 | 3.64547E-07 | -1.00188E-08 | 9.54268E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.29 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 47.1 | mm | 0.45 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67 | mm | 0.87 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The focal lengths are 0.7 to 1.1 % longer than printed.
- The heading prints 36 mm for the short end, the table 36.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
