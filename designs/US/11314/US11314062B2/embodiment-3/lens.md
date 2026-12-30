# Dot projector lens, 3 lenses, 4.2 mm, NA 0.18

- lens: US11314062B2/embodiment-3
- source: US11314062B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.2
- numerical_aperture: 0.18
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Jiangxi Lianyi Optics, from the patent "Collimating
lens, projecting module and mobile phone". It throws the pattern of a flat laser chip on the scene
for depth sensing. The table starts at the laser chip; the light leaves the lens nearly parallel.
All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is near 0.94 um, calculated, see Notes. The Abbe number is the printed one, for
  the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.25 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.18.
- Field: object heights up to 0.53.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.647 | 0.524 | 1.616 / 23.529 | asphere |
| 2 | 1.412 | 0.592 | air | asphere |
| 3 | -0.726 | 0.17 | 1.616 / 23.529 | asphere |
| 4 | 1.232 | 0.773 | air | asphere |
| 5 | 21.774 | 0.641 | 1.616 / 23.529 | asphere |
| 6 | -1.054 | 0.4 | air | asphere |
| 7 | infinity | 300 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.715 | -4.58E-01 | 4.93E+00 | -1.98E+01 | 4.06E+01 | -3.52E+01 |
| 2 | 2.226 | -8.59E-01 | 4.69E+00 | -2.95E+01 | 6.81E+01 | -5.88E+01 |
| 3 | -2.965 | -8.18E+00 | 1.96E+01 | -1.91E+02 | 1.32E+03 | 0 |
| 4 | -46.31 | -2.03E+00 | 1.12E+01 | -1.79E+01 | 9.95E+01 | -2.95E+02 |
| 5 | -78.787 | -5.53E-03 | -1.01E-01 | 5.38E-02 | 3.22E-01 | -2.73E-01 |
| 6 | -0.263 | 2.2E-02 | 3.87E-02 | -1.58E-01 | 2.07E-01 | -3E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.017 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints indices at the d line (1.640 and 1.516). With them the lens is badly
  blurred with the laser chip at the printed distance. The same plastics have 1.616 and 1.507 near
  0.94 um. The first is the value that patents of other makers print or need for this plastic. The
  second is calculated: with it the printed focal length and the printed ratio f2/f1 come out in
  examples 1, 2 and 4. With these indices all four examples are sharp with the chip within 0.02 mm
  of the printed distance.
- The half size of the laser chip, 0.53 mm, is calculated from the printed ratio of total length to
  picture height.
- The table was read by an AI from the text of the patent and traced before it was taken.
