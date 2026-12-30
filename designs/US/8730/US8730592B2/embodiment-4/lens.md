# Endoscope lens for front and side view, front path, 0.614 mm, f/5.6

- lens: US8730592B2/embodiment-4
- source: US8730592B2
- example: Embodiment 4, in text.md
- type: endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.614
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

- Object at a distance of 8.836 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.8830 / 40.8 | element 1 |
| 2 | 1.611 | 0.7 | air |  |
| 3 | -50.75 | 0.85 | 1.5163 / 64.1 | element 2, asphere |
| 4 | 2.179 | 1.396 | air | asphere |
| 5 | -0.828 | 0.4 | 1.5163 / 64.1 | element 3 |
| 6 | -1.161 | 0.1 | air |  |
| 7 | infinity | 0.863 | air | stop |
| 8 | 21.24 | 1.35 | 1.8040 / 46.6 | element 4 |
| 9 | -2.513 | 0.285 | air |  |
| 10 | 7.223 | 1.5 | 1.7292 / 54.7 | element 5 |
| 11 | -3.444 | 0.4 | 1.9229 / 18.9 | element 6 |
| 12 | 7.489 | 0.1 | air |  |
| 13 | 3.922 | 1 | 1.5163 / 64.1 | element 7 |
| 14 | -3.548 | 0.75 | air | asphere |
| 15 | infinity | 2 | 1.5163 / 64.1 | element 8 |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.66474E-02 | -3.53765E-03 | 2.86303E-04 | -4.91689E-06 |
| 4 | 0 | 5.8559E-02 | -4.50177E-02 | 1.08714E-02 | -8.24111E-04 |
| 14 | 0 | -4.87606E-02 | 1.36108E-01 | -8.85664E-02 | 2.3682E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.614 | mm | 0.00246 | printed | the text behind numerical value data 4 |
| im | paraxial image distance from the last surface |  | 0 | mm | 0.11 | printed | numerical value data 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies 0.08 mm in front of the printed place, in all four embodiments alike.
- The light from the side is not in this file. It enters lens 2 through a cylinder of radius 2.7
  around the axis, is reflected at the outer parts of surfaces 4 and 3, and then goes on through the
  middle of surface 4. In the table of the patent the cylinder is surface 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
