# Laser scanner with a flat plate that has one aspheric face, f = 300 mm, aspheric back

- lens: US4926195A/table-8
- source: US4926195A
- example: Tables 7, 8 and 9, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanner by Konica for a printer. A lens in front of the turning mirror focuses the laser on
the drum. After the mirror only one plate is needed. One of its faces is slightly aspheric and
flattens the picture along the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The mirror behind the first lenses turns the beam. The light path is listed straight, for the beam
  in the middle of the scan line. For another place on the line, turn the beam by the scan angle
  about the center of the mirror surface; what comes before the mirror stays in place.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 128.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 4 | 1.5 / 60 |  |
| 2 | -300 | 15 | air |  |
| 3 | infinity | 135 | air | turning mirror (polygon), stop, unfolded |
| 4 | infinity | 10 | 1.5 / 60 | correction element, asphere |
| 5 | infinity | 142.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 5.16244E-08 | -6.52351E-13 | 8.03265E-17 | 1.2925E-22 | 1.3658E-28 | 1.19846E-34 | 9.3208E-41 | 7.25877E-47 | 5.6857E-52 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front_lens | focal length of the lens in front of the mirror |  | 300 | mm | 3 | printed | text |
| height_front_1 | height of the middle ray on the front of the correction element | when it meets the drum at 128.6 mm | 58.919 | mm | 0.05 | printed | Table 9 |
| height_front_2 | height of the middle ray on the front of the correction element | when it meets the drum at 58.366 mm | 27.557 | mm | 0.05 | printed | Table 9 |
| height_back_1 | height of the middle ray on the back of the correction element | when it meets the drum at 128.6 mm | 61.89 | mm | 0.06 | printed | Table 9 |
| height_back_2 | height of the middle ray on the back of the correction element | when it meets the drum at 58.366 mm | 28.907 | mm | 0.06 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no Abbe numbers. 60 is a placeholder.
- The patent gives no beam size for this example.
- The text names 500 mm for the lens of this example. The radii of Table 7 give 300 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
