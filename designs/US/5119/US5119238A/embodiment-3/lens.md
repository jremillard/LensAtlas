# Endoscope objective F/2.311, field 140 degrees

- lens: US5119238A/embodiment-3
- source: US5119238A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.311
- half_field_deg: 70.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for the tip of an endoscope, with one aspheric surface behind the stop that takes away
much of the barrel distortion. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6385 | 0.7126 | 1.51633 / 64.15 |  |
| 2 | 0.8144 | 0.5293 | air |  |
| 3 | infinity | 0.9365 | 1.72916 / 54.68 |  |
| 4 | -1.0851 | 0.2036 | air |  |
| 5 | infinity | 0.9569 | 1.56384 / 60.69 |  |
| 6 | -1.6287 | 0.2036 | air | asphere |
| 7 | 2.9358 | 1.3838 | 1.72916 / 54.68 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -5.7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 3 |
| image_height | image height | half field 70 degrees | 1.24 | mm | 0.0062 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The image lies on or very close to the last surface, where the bundle of glass fibers begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
