# US6034824A, table 2: three-lens projection lens for a television tube

- lens: US6034824A/table-2
- source: US6034824A
- example: Table 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: index
- configurations: 1
- object: finite
- focal_length_mm: 77.95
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

- Object at a distance of 735.4 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/1.4 for drawings.
- Half field: 35 degrees.
- Image: surface 10, sphere with the radius -350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.376 | 8 | 1.492 | asphere |
| 2 | 110.76 | 17.86 | air | asphere |
| 3 | infinity | 4.44 | air | stop ST1 |
| 4 | 112.5 | 22.84 | 1.589 |  |
| 5 | -76.87 | 5 | air |  |
| 6 | infinity | 34.42 | air | stop ST2 |
| 7 | -49.873 | 3.5 | 1.492 | asphere |
| 8 | -50 | 14.45 | 1.440 | cooling liquid |
| 9 | infinity | 14.1 | 1.563 | glass of the tube |
| 10 | -350 |  |  | image |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.405 | 4.6E-07 | -7.63E-10 | 8.1E-13 | -1.73E-15 | 2.81E-20 | 2.7E-22 |
| 2 | 7.28 | 2.77E-06 | -8.87E-09 | 1.91E-11 | -2.35E-14 | 1.3E-17 | -2.83E-21 |
| 7 | 0.782 | -4.56E-06 | 1.12E-08 | -3.01E-11 | 4.2E-14 | -2.88E-17 | 8.03E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 77.95 | mm | 0.4 | printed | Table 4 |
| f_group1 | focal length of lens 1 | without aspheric terms | 229.9 | mm | 1.4 | printed | Table 4, calculated from the printed ratio |
| f_group2 | focal length of lens 2 | without aspheric terms | 80.9 | mm | 0.5 | printed | Table 4, calculated from the printed ratio |
| f_group3 | focal length of the last lens with liquid, tube glass and picture surface | air behind it | -145.2 | mm | 2.2 | printed | Table 4, calculated from the printed ratio |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the radius of surface 8 is printed as 50 without a minus sign. With -50, as in Table 3,
  the third group has the focal length that follows from Table 4 (-145.2 mm) and the rays at the
  edge of the field reach the picture; with +50 it is -112 mm.
- Stop: the patent calls ST1 and ST2 field stops and does not say how wide they are. ST1 is taken as
  the stop.
- Field: the text says 35 degrees or more for the lenses of this patent.
- The index is printed with three digits. The text gives the 1.492 of the first lens for the d line;
  for the other materials it does not name the color.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 77.15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
