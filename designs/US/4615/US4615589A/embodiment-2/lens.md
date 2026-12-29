# Projection lens for a television tube, F/0.91, 43 degrees

- lens: US4615589A/embodiment-2
- source: US4615589A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.91
- half_field_deg: 21.5
- wavelength_um: 0.54607
- reading: AI

## Description

A very fast lens for projection television, by Matsushita. Two plastic lenses with aspheres on both
sides correct a strong glass lens in the middle. Because the glass lens does most of the work,
warmth hardly moves the picture. In the table the light goes from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 662.21 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image: surface 8, sphere with the radius 3300.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.85 | 26.38 | 1.493 / 57.2 | asphere |
| 2 | 5924.7 | 66.29 | air | asphere |
| 3 | 95.48 | 21.1 | 1.591 / 61.0 |  |
| 4 | -179.41 | 33.82 | air |  |
| 5 | -47.36 | 5.28 | 1.493 / 57.2 | asphere |
| 6 | 426.78 | 13.1 | air | asphere |
| 7 | infinity | 8.24 | 1.507 / 50.7 | window of the picture tube |
| 8 | 3300 |  |  | image |

Materials are index / Abbe number at the e line.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.51429E-07 | -8.97065E-12 | -1.42747E-14 | -2.71508E-19 |
| 2 | 0 | 6.86612E-08 | -8.13073E-12 | -1.18013E-14 | 2.05984E-18 |
| 5 | 0 | -2.11463E-06 | 2.43354E-09 | -8.61289E-13 | 3.11704E-16 |
| 6 | 0 | -1.15615E-06 | 6.71993E-10 | -2.18493E-13 | 3.73693E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the phosphor behind the window of the tube.
- The phosphor (the image) has a radius of 3300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
