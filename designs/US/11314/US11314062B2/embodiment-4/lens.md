# Dot projector lens, 3 lenses, 3.7 mm, NA 0.2

- lens: US11314062B2/embodiment-4
- source: US11314062B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7
- numerical_aperture: 0.2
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

- Object at a distance of 0.489 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.2.
- Field: object heights up to 0.39.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.663 | 0.428 | 1.616 / 23.529 | asphere |
| 2 | 1.595 | 0.705 | air | asphere |
| 3 | -0.596 | 0.2 | 1.507 / 57.038 | asphere |
| 4 | 2.063 | 0.703 | air | asphere |
| 5 | 54.356 | 0.573 | 1.616 / 23.529 | asphere |
| 6 | -1.067 | 0.35 | air | asphere |
| 7 | infinity | 300 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.735 | -7.4E-01 | 6.7E+00 | -3.86E+01 | 1.26E+02 | -1.51E+02 |
| 2 | 0.738 | -1.33E+00 | 1.1E+01 | -9.32E+01 | 4.12E+02 | -6.5E+02 |
| 3 | 0.044 | -5.13E+00 | -1.74E+01 | 2.25E+02 | -5.55E+02 | 1.01E+03 |
| 4 | 16.802 | -3.34E+00 | 1.23E+01 | -1.49E+01 | 3.7E+01 | -1.97E+02 |
| 5 | 40.038 | 4.57E-02 | -5E-01 | 9.75E-01 | -6.71E-01 | 1.38E-01 |
| 6 | -0.203 | 5.32E-02 | -8.18E-02 | -4.35E-03 | 1.17E-01 | -2.03E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.015 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints indices at the d line (1.640 and 1.516). With them the lens is badly
  blurred with the laser chip at the printed distance. The same plastics have 1.616 and 1.507 near
  0.94 um. The first is the value that patents of other makers print or need for this plastic. The
  second is calculated: with it the printed focal length and the printed ratio f2/f1 come out in
  examples 1, 2 and 4. With these indices all four examples are sharp with the chip within 0.02 mm
  of the printed distance.
- The half size of the laser chip, 0.39 mm, is calculated from the printed ratio of total length to
  picture height.
- The table was read by an AI from the text of the patent and traced before it was taken.
