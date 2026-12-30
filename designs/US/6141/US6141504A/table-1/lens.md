# Eyepiece of a reflex camera, 4 elements, 74.9 to 90.1 mm

- lens: US6141504A/table-1
- source: US6141504A
- example: Table 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 74.9 to 90.11
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single lens reflex camera by Asahi (Pentax) from the patent "Finder optical
system". It has four elements with three aspheric surfaces and is made of two plastics. The third
lens from the focusing screen moves and sets the eyepiece from 0 to -2 dioptres. The patent keeps
the size of the picture for the eye constant by changing the field frame.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: image heights up to 16.56.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d2 | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 74.9 | inf | 1.331 | 0.77 | 78.7237 |
| 2 | 82 | -1000 | 0.906 | 1.197 | 78.8662 |
| 3 | 90.11 | -500 | 0.5 | 1.601 | 78.5068 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15 | 1.2 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 56.198 | d2 | air |  |
| 3 | 27.01 | 3.489 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -22.019 | d4 | air |  |
| 5 | 25.353 | 2.838 | 1.58547 / 29.9 | element 3 |
| 6 | -120.946 | 0.1 | air |  |
| 7 | 33.693 | 2.4 | 1.58547 / 29.9 | element 4 |
| 8 | 17.663 | d8 | air | to the focusing screen, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.236E-05 | -1.616E-07 |
| 3 | 0 | -5.179E-05 | 1.283E-07 |
| 8 | 0 | 3.473E-05 | -7.122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.9 | mm | 0.3 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.328 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 90.11 | mm | 0.36 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the focusing screen to the eye. Here the order is turned
  around: the light comes from the eye.
- The three positions are 0, -1 and -2 dioptres. The picture that the eye sees is 1000 or 500 mm
  away on the side of the lens, so the light of the eye runs towards a point behind surface 1: the
  object distances are negative. The distance of the focusing screen is calculated. It stays within
  0.4 mm, which confirms the table.
- Field: the half height of the frame of 24 x 36 mm, at 92 % coverage, is 16.56 along the long side;
  the patent prints whole angles of 25.0, 24.1 and 23.3 degrees for it.
- The table was read by an AI from the text of the patent and traced before it was taken.
