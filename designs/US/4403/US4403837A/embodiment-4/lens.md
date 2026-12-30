# Endoscope objective, 117 degrees

- lens: US4403837A/embodiment-4
- source: US4403837A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 58.55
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
- Field: image heights up to 0.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6057 | 0.419 | 1.58913 / 60.97 |  |
| 2 | 0.5576 | 0.89 | air |  |
| 3 | infinity | 0.063 | air | stop |
| 4 | -3.0774 | 0.827 | 1.6968 / 55.52 |  |
| 5 | -1.2991 | 0.094 | air |  |
| 6 | 11.2785 | 0.775 | 1.6968 / 55.52 |  |
| 7 | -3.1151 | 0.094 | air |  |
| 8 | 3.0399 | 1.454 | 1.618 / 63.38 |  |
| 9 | -1.6361 | 0.366 | 1.84666 / 23.90 |  |
| 10 | 4.3013 | 0.335 | air |  |
| 11 | 1.6852 | 1.297 | 1.51633 / 64.15 |  |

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
- The sharpest picture near the axis lies 0.06 in front of the printed end of the glass, the place
  of the picture for the whole curved field.
- The table was read by an AI from the text of the patent and traced before it was taken.
