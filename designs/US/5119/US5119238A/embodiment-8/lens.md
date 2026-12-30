# Endoscope objective F/2.271, field 152.9 degrees

- lens: US5119238A/embodiment-8
- source: US5119238A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.271
- half_field_deg: 76.45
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

- Object at a distance of 12.6857 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3436 | 0.6343 | 1.88300 / 40.78 |  |
| 2 | 1.2606 | 1.0307 | air |  |
| 3 | infinity | 0.8721 | 1.83350 / 21.00 |  |
| 4 | -2.6133 | 0.3806 | air |  |
| 5 | infinity | 0.3171 | air |  |
| 6 | -3.0192 | 0.4599 | 1.83350 / 21.00 |  |
| 7 | 8.2901 | 1.2527 | 1.72916 / 54.68 |  |
| 8 | -2.3516 | 0.1586 | air |  |
| 9 | 4.8681 | 2.0456 | 1.56384 / 60.69 |  |
| 10 | -2.2238 | 0.3171 | air | asphere |
| 11 | 10.2453 | 1.7919 | 1.72916 / 54.68 |  |
| 12 | -2.5498 | 0.717 | 1.83350 / 21.00 |  |
| 13 | infinity | 0.07361097 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -2.0132 | 5.0514E-03 | 2.0009E-03 | 4.771E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 8 |
| image_height | image height | half field 76.45 degrees | 1.4271 | mm | 0.0071 | printed | Embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the image is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
