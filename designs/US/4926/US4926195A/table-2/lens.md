# Laser scanner with a flat plate that has one aspheric face, f = 500 mm, aspheric front

- lens: US4926195A/table-2
- source: US4926195A
- example: Tables 1, 2 and 3, in text.md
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
- Field: image heights up to 125.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 4 | 1.5 / 60 |  |
| 2 | -500 | 15 | air |  |
| 3 | infinity | 153 | air | turning mirror (polygon), stop, unfolded, asphere |
| 4 | infinity | 10 | 1.5 / 60 | correction element |
| 5 | infinity | 324.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.4298E-08 | -7.60635E-15 | -7.59422E-21 | -1.11838E-26 | -1.85746E-32 | -3.14674E-38 | -5.27756E-44 | -8.6567E-50 | -1.39635E-55 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front_lens | focal length of the lens in front of the mirror |  | 500 | mm | 5 | printed | text |
| height_front_1 | height of the middle ray on the front of the correction element | when it meets the drum at 125.63 mm | 39.495 | mm | 0.05 | printed | Table 3 |
| height_front_2 | height of the middle ray on the front of the correction element | when it meets the drum at 68.552 mm | 21.633 | mm | 0.05 | printed | Table 3 |
| height_back_1 | height of the middle ray on the back of the correction element | when it meets the drum at 125.63 mm | 41.204 | mm | 0.06 | printed | Table 3 |
| height_back_2 | height of the middle ray on the back of the correction element | when it meets the drum at 68.552 mm | 22.572 | mm | 0.06 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no Abbe numbers. 60 is a placeholder.
- The patent gives no beam size for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
