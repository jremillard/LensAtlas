# Endoscope objective F/2.268, field 153.1 degrees

- lens: US5119238A/embodiment-7
- source: US5119238A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.268
- half_field_deg: 76.55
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

- Object at a distance of 12.7186 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1304 | 0.6359 | 1.88300 / 40.78 |  |
| 2 | 1.1526 | 0.8744 | air |  |
| 3 | -7.8935 | 0.7631 | 1.83350 / 21.00 |  |
| 4 | -2.9285 | 0.3816 | air |  |
| 5 | infinity | 0.0477 | air |  |
| 6 | infinity | 1.3355 | 1.72916 / 54.68 |  |
| 7 | -1.5517 | 0.4769 | 1.83350 / 21.00 |  |
| 8 | -4.186 | 0.159 | air |  |
| 9 | infinity | 1.5103 | 1.56384 / 60.69 |  |
| 10 | -1.8219 | 0.318 | air | asphere |
| 11 | 4.2353 | 2.2258 | 1.72916 / 54.68 |  |
| 12 | -2.5835 | 1.0334 | 1.83350 / 21.00 |  |
| 13 | infinity | 0.05734144 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1.0224 | -2.1875E-03 | 3.6823E-03 | -4.8693E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 7 |
| image_height | image height | half field 76.55 degrees | 1.4308 | mm | 0.0072 | printed | Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the image is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
