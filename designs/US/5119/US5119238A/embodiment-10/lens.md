# Endoscope objective F/2.406, field 116 degrees

- lens: US5119238A/embodiment-10
- source: US5119238A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.406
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

- Object at a distance of 14.8382 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5972 | 0.6492 | 1.51633 / 64.15 |  |
| 2 | 0.7478 | 0.618 | air |  |
| 3 | -18.2847 | 0.8606 | 1.72916 / 54.68 |  |
| 4 | -1.1546 | 0.1855 | air |  |
| 5 | -23.3371 | 1.5212 | 1.56384 / 60.69 |  |
| 6 | -2.6919 | 0.1855 | air |  |
| 7 | 1.7835 | 1.7927 | 1.72916 / 54.68 | asphere |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -5.4223 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 10 |
| image_height | image height | half field 58 degrees | 1.1314 | mm | 0.0057 | printed | Embodiment 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The image lies on or very close to the last surface, where the bundle of glass fibers begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
