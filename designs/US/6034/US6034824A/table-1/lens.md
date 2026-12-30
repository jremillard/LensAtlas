# US6034824A, table 1: three-lens projection lens for a television tube

- lens: US6034824A/table-1
- source: US6034824A
- example: Table 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- focal_length_mm: 75.81
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

Three lenses of plastic and glass throw the picture of a small television tube onto a large screen.
The last lens is coupled to the tube with a cooling liquid. The front and the back lens have
aspheric surfaces. The phosphor lies on the curved inside of the tube glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 737.4 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/1.4 for drawings.
- Half field: 35 degrees.
- Image: surface 10, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.842 | 10 | 1.492 | asphere |
| 2 | 99.254 | 14.92 | air | asphere |
| 3 | infinity | 2.59 | air | stop ST1 |
| 4 | 126.78 | 25 | 1.589 |  |
| 5 | -72.21 | 1 | air |  |
| 6 | infinity | 41.99 | air | stop ST2 |
| 7 | -62.341 | 4 | 1.492 | asphere |
| 8 | -45 | 9 | 1.440 | cooling liquid |
| 9 | infinity | 14.1 | 1.563 | glass of the tube |
| 10 | -350 |  |  | image |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.907 | -1.34E-06 | 9.01E-10 | -2.87E-12 | 3.5E-16 | 1.25E-19 | -1.55E-22 |
| 2 | -0.919 | 2.07E-06 | -1.45E-09 | 2.34E-12 | -3.92E-15 | 1.82E-18 | -1.86E-22 |
| 7 | 1.434 | -8.74E-06 | 1.4E-08 | -2.46E-11 | 2.53E-14 | -1.4E-17 | 3.22E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 75.81 | mm | 0.4 | printed | Table 4 |
| f_group1 | focal length of lens 1 | without aspheric terms | 240.7 | mm | 1.4 | printed | Table 4, calculated from the printed ratio |
| f_group2 | focal length of lens 2 | without aspheric terms | 81.6 | mm | 0.5 | printed | Table 4, calculated from the printed ratio |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent calls ST1 and ST2 field stops and does not say how wide they are. ST1 is taken as
  the stop.
- Field: the text says 35 degrees or more for the lenses of this patent.
- The index is printed with three digits. The text gives the 1.492 of the first lens for the d line;
  for the other materials it does not name the color.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 75.15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
