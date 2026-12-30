# Endoscope objective F/2.23, field 132.8 degrees

- lens: US5119238A/embodiment-6
- source: US5119238A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.23
- half_field_deg: 66.4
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

- Object at a distance of 13.986 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8881 | 0.5594 | 1.88300 / 40.78 |  |
| 2 | 1.2769 | 0.7832 | air |  |
| 3 | -16.4783 | 0.8392 | 1.83350 / 21.00 |  |
| 4 | -2.5762 | 0.4336 | air |  |
| 5 | infinity | 0.042 | air |  |
| 6 | infinity | 1.1469 | 1.72916 / 54.68 |  |
| 7 | -1.4238 | 0.4196 | 1.83350 / 21.00 |  |
| 8 | -5.1105 | 0.1399 | air |  |
| 9 | infinity | 1.7762 | 1.56384 / 60.69 |  |
| 10 | -1.5832 | 0.2797 | air | asphere |
| 11 | 4.0643 | 1.958 | 1.72916 / 54.68 |  |
| 12 | -2.2727 | 0.9091 | 1.83350 / 21.00 |  |
| 13 | infinity | 0.05193888 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -0.883 | -5.5925E-03 | 1.4314E-02 | -2.1685E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 6 |
| image_height | image height | half field 66.4 degrees | 1.2587 | mm | 0.0063 | printed | Embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the image is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
