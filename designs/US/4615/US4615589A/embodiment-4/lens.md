# Projection lens for a television tube, F/0.91, 42 degrees

- lens: US4615589A/embodiment-4
- source: US4615589A
- example: Embodiment 4, in text.md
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

- Object at a distance of 662.91 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image: surface 8, sphere with the radius 3300.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.65 | 25.86 | 1.493 / 57.2 | asphere |
| 2 | -1725.11 | 71.74 | air | asphere |
| 3 | 91.89 | 20.74 | 1.591 / 61.0 |  |
| 4 | -173.96 | 28.79 | air |  |
| 5 | -48.98 | 5.29 | 1.493 / 57.2 | asphere |
| 6 | 230.42 | 12.84 | air | asphere |
| 7 | infinity | 8.26 | 1.507 / 50.7 | window of the picture tube |
| 8 | 3300 |  |  | image |

Materials are index / Abbe number at the e line.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.62514E-07 | 1.65749E-11 | -1.15022E-14 | 2.08546E-19 |
| 2 | 0 | 6.31935E-08 | 1.66052E-11 | -8.53085E-15 | 1.84499E-18 |
| 5 | 0 | -2.37721E-06 | 2.71072E-09 | -7.82137E-13 | 2.23478E-16 |
| 6 | 0 | -1.24575E-06 | 5.99609E-10 | -1.7152E-13 | 4.68038E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the phosphor behind the window of the tube.
- The phosphor (the image) has a radius of 3300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
