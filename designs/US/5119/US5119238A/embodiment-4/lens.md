# Endoscope objective F/2.364, field 120 degrees

- lens: US5119238A/embodiment-4
- source: US5119238A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.364
- half_field_deg: 60.0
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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.329 | 0.6733 | 1.51633 / 64.15 |  |
| 2 | 0.6504 | 0.8314 | air |  |
| 3 | 23.318 | 0.8938 | 1.72916 / 54.68 |  |
| 4 | -1.2384 | 0.4879 | air |  |
| 5 | -26.3472 | 1.8788 | 1.56384 / 60.69 |  |
| 6 | -1.1977 | 0.2165 | air | asphere |
| 7 | 4.612 | 1.4349 | 1.72916 / 54.68 |  |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1.9042 | 1.1599E-02 | 9.4886E-03 | 2.3421E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Embodiment 4 |
| image_height | image height | half field 60 degrees | 1.2837 | mm | 0.0064 | printed | Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The text prints r_6 = -1.977. A digit 1 is lost: with -1.1977 the focal length is 1, the image
  lies on the last surface, the image height is the printed 1.2837, and the printed ratio (n - n')/r
  = 0.471 fits. With -1.977 none of this holds.
- The image lies on or very close to the last surface, where the bundle of glass fibers begins.
- The table was read by an AI from the text of the patent and traced before it was taken.
