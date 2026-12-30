# Laser scanning lens, 1 element, 139.256 mm

- lens: US5875051A/second-embodiment-example-7
- source: US5875051A
- example: Second embodiment, Example 7, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 139.256
- half_field_deg: 40
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of one lens. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 33.047 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.181 | 11.223 | 1.57210 | asphere |
| 2 | -161.581 | 134.898 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -15.522 | -4.90025E-07 | -3.620007E-11 | 1.57778E-14 | -4.52347E-18 |
| 2 | 4.90839 | 2.30522E-08 | -1.60484E-10 | -5.10123E-14 | 1.5901E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 139.256 | mm | 0.557 | printed | second embodiment of the patent, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror is parallel.
- D1 of surface 1: the patent prints 4.52347e-18. The minus sign of Examples 8 and 9 is taken; with
  it the focus at 45 degrees is less far off.
- Check: from 0 to 40 degrees the focus along the scan line stays within 5.2 mm of the drum.
- The patent gives only the shape along the scan line for this example. It says that both surfaces
  are special toric surfaces, whose radius across the scan line is chosen freely. Here the surfaces
  are printed as if they were round; use the lens only along the scan line.
- The patent does not print the half field for this example. 40 degrees gives about the printed
  scanning width.
- The table was read by an AI from the text of the patent and traced before it was taken.
