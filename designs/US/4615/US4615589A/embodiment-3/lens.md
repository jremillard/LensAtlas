# Projection lens for a television tube, F/0.91, 42 degrees

- lens: US4615589A/embodiment-3
- source: US4615589A
- example: Embodiment 3, in text.md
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

- Object at a distance of 663.54 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image: surface 8, sphere with the radius 3300.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.78 | 26.44 | 1.493 / 57.2 | asphere |
| 2 | -2018.23 | 70.8 | air | asphere |
| 3 | 92.07 | 21.15 | 1.591 / 61.0 |  |
| 4 | -172.79 | 29.1 | air |  |
| 5 | -48.6 | 5.29 | 1.493 / 57.2 | asphere |
| 6 | 236.13 | 12.95 | air | asphere |
| 7 | infinity | 8.26 | 1.507 / 50.7 | window of the picture tube |
| 8 | 3300 |  |  | image |

Materials are index / Abbe number at the e line.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.6698E-07 | 1.50245E-11 | -1.28204E-14 | -6.59436E-20 |
| 2 | 0 | 4.79662E-08 | 1.64343E-11 | -9.48377E-15 | 1.65452E-18 |
| 5 | 0 | -2.39095E-06 | 2.7099E-09 | -7.72658E-13 | 2.16729E-16 |
| 6 | 0 | -1.16709E-06 | 6.06623E-10 | -1.79295E-13 | 4.14666E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the phosphor behind the window of the tube.
- The phosphor (the image) has a radius of 3300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
