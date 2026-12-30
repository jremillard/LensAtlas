# Microscope eyepiece with one asphere, 3 elements, 54 degrees, f/4

- lens: US5488512A/table-i
- source: US5488512A
- example: Table I
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-field microscope eyepiece by Carl Zeiss. A pressed lens of simple glass with one aspheric
surface does most of the work, and a cemented pair corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.76 | air | eye |
| 2 | 1.46068 | 0.412 | 1.52301 / 59.48 | element 1 |
| 3 | -0.80388 | 0.004 | air | asphere |
| 4 | infinity | 0.072 | 1.78472 / 25.76 | element 2 |
| 5 | 0.97624 | 0.348 | 1.58913 / 61.27 | element 3 |
| 6 | -1.96192 | 0.71 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.2606E-01 | 3.812E-02 | -2.0814E-01 | 1.2352E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.02 | printed | table I |
| bf | distance from the last surface to the image |  | 0.71 | mm | 0.01 | printed | table I, d_6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point, at the printed distance d_1.
- The patent makes it 25 mm long for a magnification of 10 times and a picture 25 mm wide.
- The focal length comes out at 1.0195 in both tables of the patent, so the unit of the tables is a
  little smaller than the focal length. The image distance agrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
