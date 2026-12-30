# Zoom lens, embodiment 2

- lens: US5760966A/embodiment-2
- source: US5760966A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.76 to 84.85
- f_number: 1.68 to 2.84
- half_field_deg: 33.6 to 1.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13 elements and 1
aspheric surface. The focal length is 3.76 to 84.85 mm at f/1.68 to 2.84, with a half field of 33.6
to 1.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.76 | 1.68 | 33.6 | 0.5 | 30.93 | 1.69 | 8.32 | 4.422661 |
| 2 | 14.998 | not given | not given | 17.87 | 13.56 | 5.28 | 4.73 | 4.448259 |
| 3 | 84.85 | 2.84 | 1.45 | 29.48 | 1.95 | 1.58 | 8.43 | 4.467055 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.504 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 30.528 | 5.25 | 1.62299 / 58.1 | element 2 |
| 3 | -402.505 | 0.1 | air |  |
| 4 | 30.513 | 3.36 | 1.62299 / 58.1 | element 3 |
| 5 | 99.82 | d5 | air |  |
| 6 | 80 | 0.62 | 1.72 / 50.3 | element 4 |
| 7 | 8.592 | 2.69 | air |  |
| 8 | -12.066 | 0.61 | 1.72 / 50.3 | element 5 |
| 9 | 7.522 | 2.71 | 1.78471 / 25.7 | element 6 |
| 10 | 54.54 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 23.729 | 3.13 | 1.497 / 81.6 | element 7 |
| 13 | -11.076 | 0.75 | 1.78471 / 25.7 | element 8 |
| 14 | -17.136 | 0.1 | air |  |
| 15 | 15.29045 | 2.6 | 1.58913 / 61.2 | element 9, asphere |
| 16 | -42.741 | d16 | air |  |
| 17 | -37.542 | 0.55 | 1.62041 / 60.3 | element 10 |
| 18 | 14.822 | d18 | air |  |
| 19 | 20.455 | 1.7 | 1.65844 / 50.8 | element 11 |
| 20 | -20.98 | 0.1 | air |  |
| 21 | 20.219 | 0.55 | 1.80609 / 33.3 | element 12 |
| 22 | 6.299 | 0.26 | air |  |
| 23 | 8.066 | 1.98 | 1.56907 / 71.3 | element 13 |
| 24 | -52.335 | 1 | air |  |
| 25 | infinity | 3.69 | 1.51633 / 64 | filter |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -4.888957 | 9.328906E-05 | -1.012362E-06 | 1.399403E-10 | -2.327075E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.76 | mm | 0.015 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 84.85 | mm | 0.636 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surface, C. Its radius here is 1/C. The K of the
  formula of the patent is 1 for a sphere, so K here is one less.
- The far focal length comes out 0.5 percent smaller than printed. The near one agrees and the image
  stays in one plane at all positions, so this is taken as rounding of the printed spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
