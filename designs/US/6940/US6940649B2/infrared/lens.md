# Infrared lens of silicon and germanium, 100 mm, f/2

- lens: US6940649B2/infrared
- source: US6940649B2
- example: Infrared lens, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- f_number: 2
- wavelength_um: 10.0
- reading: AI

## Description

An infrared lens of three elements for 10 µm, by the University of Colorado. With a wavy extra
surface and a computer it stays sharp when its temperature changes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter 50.
- Half field: 3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.6656 | 5.707297 | 3.4178 | silicon |
| 2 | 100.9934 | 22.39862 | air |  |
| 3 | 447.046 | 8.000028 | 4.0032 | germanium |
| 4 | 50.88434 | 17.54754 | air |  |
| 5 | 455.597 | 7.999977 | 3.4178 | silicon |
| 6 | -115.6064 | 57.9967 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 57.9967 | mm | 0.25 | printed | table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent adds a wavy cubic surface that blurs the picture evenly, and a computer sharpens it
  again. That extra surface is left out here; this is the lens without it.
- The focal length was calculated: 104.8 mm. The patent names 100 mm as the design goal.
- The table was read by an AI from the text of the patent and traced before it was taken.
