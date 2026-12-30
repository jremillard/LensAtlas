# Sapphire endoscope objective, 0.8 mm, f/2.5, curved image

- lens: US6038079A/embodiment-7
- source: US6038079A
- example: Embodiment 7, table 7 in text.md
- type: endoscope objective
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.7969
- f_number: 2.5
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for an endoscope by Imagyn Medical Technologies, from the patent "Sapphire
objective system". All its parts are made of sapphire. Sapphire bends light strongly but spreads the
colors little, so one lens without other glasses is enough, and it resists scratches and heat. The
object is 20 mm away. A flat window stands in front. The picture lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.61 | 1.768 / 72.2 | window of sapphire |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.11 | air | dummy surface |
| 4 | infinity | 0.3723 | air | stop |
| 5 | 1.162 | 1.018 | 1.768 / 72.2 | sapphire, element 1, asphere |
| 6 | -0.8008 | 0.5185 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -3.011 |
| 6 | -2.395 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7969 | mm | 0.00319 | printed | Embodiment 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index 1.768 of sapphire at the d line is in the text. The Abbe number 72.2 is the usual one of
  sapphire; the text only says 65 or more.
- The stop diameters and the diameters of the faces are in the table of the patent; see text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
