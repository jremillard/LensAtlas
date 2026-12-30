# Endoscope objective F/2.335, field 116 degrees

- lens: US5119238A/embodiment-9
- source: US5119238A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.335
- half_field_deg: 58.0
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

- Object at a distance of 14.8976 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6006 | 0.6518 | 1.51633 / 64.15 |  |
| 2 | 0.7187 | 0.6297 | air |  |
| 3 | -47.6071 | 0.8922 | 1.72916 / 54.68 |  |
| 4 | -1.1611 | 0.1862 | air |  |
| 5 | -16.4898 | 1.6748 | 1.56384 / 60.69 |  |
| 6 | -1.4151 | 0.1862 | air | asphere |
| 7 | 3.4415 | 1.7049 | 1.72916 / 54.68 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -4.6578 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 9 |
| image_height | image height | half field 58 degrees | 1.1359 | mm | 0.0057 | printed | Embodiment 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The image lies on or very close to the last surface, where the bundle of glass fibers begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
