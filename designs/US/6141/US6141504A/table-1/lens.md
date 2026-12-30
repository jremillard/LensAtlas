# Eyepiece of a reflex camera, 4 plastic elements, 74.9 to 90.11 mm

- lens: US6141504A/table-1
- source: US6141504A
- example: Table 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 74.9 to 90.11
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Finder optical system". It has 4
elements and 3 aspheric surfaces. The focal length is 74.9 to 90.11 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 78.73 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a pupil of 4 mm at the eye
  for drawings.
- Field: object heights up to 19.9.
- Image plane: none, the light leaves for the eye. The distance of the eye is not printed; the last
  thickness of 15 mm is only for drawings.

| position | focal length | d4 | d6 |
|---|---|---|---|
| 1 | 74.9 | 0.77 | 1.331 |
| 2 | 82 | 1.197 | 0.906 |
| 3 | 90.11 | 1.601 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.663 | 2.4 | 1.58547 / 29.9 | element 1, asphere |
| 2 | -33.693 | 0.1 | air |  |
| 3 | 120.946 | 2.838 | 1.58547 / 29.9 | element 2 |
| 4 | -25.353 | d4 | air |  |
| 5 | 22.019 | 3.489 | 1.49176 / 57.4 | element 3 |
| 6 | -27.01 | d6 | air | asphere |
| 7 | -56.198 | 1.2 | 1.58547 / 29.9 | element 4 |
| 8 | 15 | 15 | air | to the eye, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -3.473E-05 | 7.122E-08 |
| 6 | 0 | 5.179E-05 | -1.283E-07 |
| 8 | 0 | -7.236E-05 | 1.616E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 74.9 | mm | 0.3 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 82 | mm | 0.328 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 90.11 | mm | 0.36 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the focusing screen to the eye. The distance of the screen is not printed:
  with 78.73 mm the light leaves parallel in the first position (0 dioptres), and then with -1.01
  and -1.91 dioptres in the other two, as printed (0, -1 and -2).
- The mirror prism between the screen and the eyepiece is not in the table; 78.73 mm is the length
  of its light path in air.
- Field: the printed field frame is 33.12 by 22.08 mm (Table 2, 92 % of the film picture); 19.9 mm is
  half its diagonal. Its printed apparent size at 0 dioptres is 25.0 by 16.8 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
