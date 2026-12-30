# Viewfinder eyepiece with prism, 3 elements, f = 19.6 mm

- lens: US7061684B2/embodiment-2
- source: US7061684B2
- example: Numerical data 2
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eye part of a camera viewfinder. The picture of the front lens lies on the first face of the
prism, which turns it upright. Two plastic lenses behind the prism are the eyepiece. By Olympus,
from the patent "Finder optical system and camera provided with the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: 17.4 behind surface 6, as printed in the patent.
- Aperture: 4 mm diameter at the stop.
- Field: object heights up to 3.36.
- Image plane: the lens makes a far virtual image for the eye. The last thickness is the paraxial
  image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2041 | 26.9 | 1.52542 / 55.78 | prism, unfolded |
| 2 | infinity | 1.72 | air |  |
| 3 | 14.1424 | 2.4 | 1.49236 / 57.86 | asphere |
| 4 | -23.5036 | 2.5 | air |  |
| 5 | 30.19 | 1.2 | 1.49236 / 57.86 |  |
| 6 | 22.15 | -1030.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.4048 | -1.3444E-04 | -9.8314E-07 | 4.6845E-08 | -6.224E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| eyepiece | focal length of the eyepiece | surfaces 3 to 6 alone | 19.6 | mm | 0.0784 | printed | head of the numerical data |
| angle | half of the exit field angle | object height 3.36 | 9.96 | deg | 0.2 | printed | head of the numerical data |
| diopter | convergence of the light at the eye |  | -0.8 | 1/m | 0.2 | printed | head of the numerical data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length of the two lenses behind the prism, from the table: 19.6 mm (printed 19.6).
- The light leaves with -0.95 dioptres, while -0.8 is printed. The text says that the air space can
  be changed to set it.
- Field: the text gives the diagonal of the visible picture as 6.72 mm. Half of it is used here.
- Aperture: the eye pupil of 4 mm is the one that the text assumes for condition (4).
- The table was read by an AI from the text of the patent and traced before it was taken.
