# Laser scanning lens, 1 element, 137.047 mm

- lens: US5875051A/second-embodiment-example-8
- source: US5875051A
- example: Second embodiment, Example 8, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 137.047
- half_field_deg: 45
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
- Stop: 34.511 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 274.094 | 12.045 | 1.57210 | asphere |
| 2 | -108.062 | 133.443 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.488153 | -3.90047E-07 | -3.64736E-11 | 1.52644E-14 | -4.46187E-18 |
| 2 | 2.98552 | 3.11749E-07 | 2.04686E-11 | -4.65135E-14 | 1.16507E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 137.047 | mm | 0.548 | printed | second embodiment of the patent, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror is parallel.
- Check: from 0 to 45 degrees the focus along the scan line stays within 1.2 mm of the drum.
- The patent gives only the shape along the scan line for this example. It says that both surfaces
  are special toric surfaces, whose radius across the scan line is chosen freely. Here the surfaces
  are printed as if they were round; use the lens only along the scan line.
- The patent does not print the half field for this example. 45 degrees gives about the printed
  scanning width.
- The table was read by an AI from the text of the patent and traced before it was taken.
