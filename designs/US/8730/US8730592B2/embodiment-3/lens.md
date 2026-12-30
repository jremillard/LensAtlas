# Endoscope lens for front and side view, front path, 0.596 mm, f/5.6

- lens: US8730592B2/embodiment-3
- source: US8730592B2
- example: Embodiment 3, in text.md
- type: endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.596
- f_number: 5.6
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Olympus that shows what is in front of it and, in a ring around that picture, what is
beside it. This file has the path of the light from the front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.464 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.8830 / 40.8 | element 1 |
| 2 | 1.6 | 0.7 | air |  |
| 3 | -30.168 | 0.85 | 1.5163 / 64.1 | element 2, asphere |
| 4 | 2.188 | 2.072 | air | asphere |
| 5 | infinity | 0.4 | 1.5163 / 64.1 | element 3 |
| 6 | infinity | 1.086 | air | stop |
| 7 | infinity | 1.25 | 1.7725 / 49.6 | element 4 |
| 8 | -2.247 | 0.1 | air |  |
| 9 | 9.804 | 0.4 | 1.8467 / 23.8 | element 5 |
| 10 | 1.618 | 1.5 | 1.7292 / 54.7 | element 6 |
| 11 | 10.502 | 0.1 | air |  |
| 12 | 2.857 | 1 | 1.5163 / 64.1 | element 7 |
| 13 | -16.622 | 0.75 | air | asphere |
| 14 | infinity | 2 | 1.5163 / 64.1 | element 8 |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.78649E-02 | -3.89274E-03 | -3.12008E-05 | 4.63052E-05 |
| 4 | 0 | 5.22849E-04 | -6.91877E-04 | 1.51793E-03 | -4.32471E-04 |
| 13 | 0 | -1.47489E-02 | 5.53106E-02 | -2.17956E-02 | 3.97374E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.596 | mm | 0.00238 | printed | the text behind numerical value data 3 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.11 | printed | numerical value data 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies 0.08 mm in front of the printed place, in all four embodiments alike.
- The light from the side is not in this file. It enters lens 2 through a cylinder of radius 2.7
  around the axis, is reflected at the outer parts of surfaces 4 and 3, and then goes on through the
  middle of surface 4. In the table of the patent the cylinder is surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
