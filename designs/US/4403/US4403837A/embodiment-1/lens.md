# Endoscope objective, 121 degrees

- lens: US4403837A/embodiment-1
- source: US4403837A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 60.35
- numerical_aperture: 0.016
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle objective for the tip of an endoscope, by Olympus. Six lenses, the first strongly
negative, make a small picture on the end of a bundle of glass fibers. From the patent "Objective
for endoscopes". All lengths are for a focal length of 1 and have to be scaled.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.016.
- Field: image heights up to 0.952.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.88 | 0.404 | 1.51633 / 64.15 |  |
| 2 | 0.53 | 0.719 | air |  |
| 3 | infinity | 0.09 | air | stop |
| 4 | -6.338 | 0.809 | 1.58913 / 61.11 |  |
| 5 | -1.092 | 0.503 | air |  |
| 6 | 21.493 | 0.764 | 1.58913 / 61.11 |  |
| 7 | -2.923 | 0.09 | air |  |
| 8 | 2.329 | 1.419 | 1.618 / 63.38 |  |
| 9 | -1.616 | 0.359 | 1.84666 / 23.9 |  |
| 10 | 5.067 | 0.305 | air |  |
| 11 | 2.432 | 0.872 | 1.51633 / 64.15 |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is cemented to a bundle of glass fibers, so the picture lies on its last, plane surface
  (surface r11 of the patent), in glass.
- Aperture: the table prints NA = 0.016, in example 1 with the words "image side". It is the value
  on the side of the object: it gives F/2.0, as usual for a lens in front of a fiber bundle. On the
  image side it would be F/31, far too dark.
- The table was read by an AI from the text of the patent and traced before it was taken.
