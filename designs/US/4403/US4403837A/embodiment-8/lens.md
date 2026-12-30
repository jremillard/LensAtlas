# Endoscope objective, 119 degrees

- lens: US4403837A/embodiment-8
- source: US4403837A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.3
- numerical_aperture: 0.015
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
- Numerical aperture at the object 0.015.
- Field: image heights up to 0.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7004 | 0.432 | 1.58913 / 60.97 |  |
| 2 | 0.5749 | 0.9397 | air |  |
| 3 | infinity | 0.0649 | air | stop |
| 4 | -3.6 | 0.8694 | 1.72916 / 54.68 |  |
| 5 | -1.3953 | 0.0972 | air |  |
| 6 | 12.7642 | 0.7991 | 1.69680 / 55.52 |  |
| 7 | -3.2224 | 0.0972 | air |  |
| 8 | 2.93 | 1.4554 | 1.56873 / 63.16 |  |
| 9 | -2.0365 | 0.378 | 1.84666 / 23.90 |  |
| 10 | 4.4767 | 0.2592 | air |  |
| 11 | 1.7276 | 1.3391 | 1.51633 / 64.15 |  |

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
- Misprint: the table prints 0.649 for d3. With 0.0649 the focal length is 1.00 as printed, and the
  neighboring examples 7 and 9 have 0.0648 and 0.0649.
- Aperture: the table prints NA = 0.015, in example 1 with the words "image side". It is the value
  on the side of the object: it gives F/2.1, as usual for a lens in front of a fiber bundle. On the
  image side it would be F/33, far too dark.
- The sharpest picture near the axis lies 0.04 in front of the printed end of the glass, the place
  of the picture for the whole curved field.
- The table was read by an AI from the text of the patent and traced before it was taken.
