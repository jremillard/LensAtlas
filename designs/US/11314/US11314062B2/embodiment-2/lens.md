# Dot projector lens, 3 lenses, 3.7 mm, NA 0.19

- lens: US11314062B2/embodiment-2
- source: US11314062B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7
- numerical_aperture: 0.19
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

- Object at a distance of 0.42 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.19.
- Field: object heights up to 0.39.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.646 | 0.395 | 1.616 / 23.529 | asphere |
| 2 | 1.289 | 0.823 | air | asphere |
| 3 | -0.513 | 0.266 | 1.507 / 57.038 | asphere |
| 4 | 14.889 | 0.657 | air | asphere |
| 5 | 5.288 | 0.525 | 1.616 / 23.529 | asphere |
| 6 | -1.233 | 0.35 | air | asphere |
| 7 | infinity | 300 | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.818 | -9.79E-01 | 1.33E+01 | -8.81E+01 | 3.24E+02 | -4.53E+02 |
| 2 | -2.37 | -1.37E+00 | 2.43E+01 | -2.37E+02 | 1.2E+03 | -2.28E+03 |
| 3 | 0.821 | -2.8E+00 | -1.83E+01 | 4.62E+02 | -4.07E+03 | 1.93E+04 |
| 4 | -90.092 | -2.16E+00 | 4.17E+00 | 2.31E+01 | -1.43E+02 | 2.9E+02 |
| 5 | -46.983 | 1.26E-02 | -4.96E-01 | 1.19E+00 | -1.12E+00 | 4.56E-01 |
| 6 | 0.193 | 8.03E-02 | -9.47E-02 | -1.38E-02 | 3.12E-01 | -1.77E-01 |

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
