# Single plastic lens of a single-use film camera, f = 40 mm, f/8, aspheric

- lens: US4812866A/example-8
- source: US4812866A
- example: Example VIII, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.0
- f_number: 8
- wavelength_um: 0.5876
- reading: AI

## Description

The taking lens of a film package by Fuji that is sold with the film inside. It is one plastic
meniscus with two holes behind it that cut off the bad rays at the edge. Its front face is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Aperture: 3.9441 mm diameter at the stop.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.636662 | 2.6486 | 1.494757 / 57.5 | asphere |
| 2 | 13.8405 | 3.7743 | air |  |
| 3 | infinity | 1 | air | first aperture, 4.6 mm wide |
| 4 | infinity | 30.92674 | air | second aperture, 3.9441 mm wide, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.555125 | -9.48602E-05 | 1.58222E-05 | -5.31102E-07 | 7.14642E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.3 | printed | example header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front face is printed with its curvature C = 0.11578548 per mm. The radius here is 1/C.
- The film may be flat or bent along its length. The picture is 24 x 36 mm.
- The focal length from the table is 0.7 % shorter than the printed one in all examples of the
  patent. The printed index 1.494757 is that of green light; with the d-line index of acrylic
  (1.4915) the printed focal length follows.
- Field: half the diagonal of the picture of 24 x 36 mm, which the text names.
- The table was read by an AI from the text of the patent and traced before it was taken.
