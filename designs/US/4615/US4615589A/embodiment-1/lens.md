# Projection lens for a television tube, F/0.91, 42 degrees

- lens: US4615589A/embodiment-1
- source: US4615589A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.91
- half_field_deg: 21.0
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

- Object at a distance of 660.06 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image: surface 8, sphere with the radius 3300.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.31 | 26.32 | 1.493 / 57.2 | asphere |
| 2 | -11224 | 68.67 | air | asphere |
| 3 | 93.71 | 21.05 | 1.591 / 61.0 |  |
| 4 | -177.51 | 31.51 | air |  |
| 5 | -47.6 | 5.26 | 1.493 / 57.2 | asphere |
| 6 | 285.62 | 13.13 | air | asphere |
| 7 | infinity | 8.26 | 1.507 / 50.7 | window of the picture tube |
| 8 | 3300 |  |  | image |

Materials are index / Abbe number at the e line.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.56356E-07 | 3.2371E-12 | -1.40243E-14 | -1.90278E-19 |
| 2 | 0 | 5.60182E-08 | 5.47599E-12 | -1.03727E-14 | 1.66821E-18 |
| 5 | 0 | -2.31446E-06 | 2.62445E-09 | -8.12212E-13 | 2.75048E-16 |
| 6 | 0 | -1.27916E-06 | 6.26591E-10 | -2.09727E-13 | 4.68662E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the phosphor behind the window of the tube.
- The phosphor (the image) has a radius of 3300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
