# Endoscope lens for front and side view, front path, 0.61 mm, f/5.6

- lens: US8730592B2/embodiment-2
- source: US8730592B2
- example: Embodiment 2, in text.md
- type: endoscope
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.61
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

- Object at a distance of 8.517 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.8830 / 40.8 | element 1 |
| 2 | 1.498 | 0.7 | air |  |
| 3 | -8.407 | 0.85 | 1.5163 / 64.1 | element 2, asphere |
| 4 | 2.29 | 2.605 | air | asphere |
| 5 | infinity | 1.145 | air | stop |
| 6 | -8.957 | 1.25 | 1.7725 / 49.6 | element 3 |
| 7 | -2.209 | 0.1 | air |  |
| 8 | 3.795 | 1.45 | 1.7292 / 54.7 | element 4 |
| 9 | -3.196 | 0.1 | air |  |
| 10 | -3.131 | 0.4 | 1.8467 / 23.8 | element 5 |
| 11 | 2.098 | 1.2 | 1.5163 / 64.1 | element 6 |
| 12 | -6.267 | 0.75 | air | asphere |
| 13 | infinity | 2 | 1.5163 / 64.1 | element 7 |
| 14 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.18039E-02 | -7.90749E-03 | 3.92149E-04 | 6.03174E-05 |
| 4 | 0 | 3.46914E-02 | -2.63649E-02 | 7.09801E-03 | -7.50164E-04 |
| 12 | 0 | 2.07916E-02 | 2.02383E-02 | 4.69558E-02 | -1.46362E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.61 | mm | 0.00244 | printed | the text behind numerical value data 2 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.11 | printed | numerical value data 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies 0.08 mm in front of the printed place, in all four embodiments alike.
- The light from the side is not in this file. It enters lens 2 through a cylinder of radius 2.5
  around the axis, is reflected at the outer parts of surfaces 4 and 3, and then goes on through the
  middle of surface 4. In the table of the patent the cylinder is surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
