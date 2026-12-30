# Endoscope objective, 122 degrees

- lens: US4403837A/embodiment-11
- source: US4403837A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 61.145
- numerical_aperture: 0.0132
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
- Numerical aperture at the object 0.0132.
- Field: image heights up to 0.9524.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6781 | 0.4043 | 1.51633 / 64.15 |  |
| 2 | 0.5196 | 0.7126 | air |  |
| 3 | infinity | 0.0897 | air | stop |
| 4 | -5.9 | 0.7935 | 1.55963 / 61.17 |  |
| 5 | -1.1033 | 0.5032 | air |  |
| 6 | 15.7023 | 0.7637 | 1.58913 / 61.11 |  |
| 7 | -2.7568 | 0.0898 | air |  |
| 8 | 2.4139 | 1.4196 | 1.61800 / 63.38 |  |
| 9 | -1.6849 | 0.3594 | 1.84666 / 23.90 |  |
| 10 | 5.4628 | 0.3054 | air |  |
| 11 | 2.386 | 1.02 | 1.51633 / 64.15 |  |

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
- Aperture: the table prints NA = 0.0132, in example 1 with the words "image side". It is the value
  on the side of the object: it gives F/2.4, as usual for a lens in front of a fiber bundle. On the
  image side it would be F/38, far too dark.
- The table was read by an AI from the text of the patent and traced before it was taken.
