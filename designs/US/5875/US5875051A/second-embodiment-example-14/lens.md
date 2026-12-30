# Laser scanning lens, 1 element, 118.255 mm

- lens: US5875051A/second-embodiment-example-14
- source: US5875051A
- example: Second embodiment, Example 14, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 118.255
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

- Object at a distance of 675.779 from surface 1.
- Stop: 28.8 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.382 | 10.725 | 1.57210 | asphere |
| 2 | -106.959 | 140.375 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -187.605 | -3.29591E-06 | 1.9001E-09 | -1.896E-13 | -2.05784E-17 |
| 2 | 5.99435 | -3.44944E-06 | 2.49373E-09 | -1.83255E-12 | 1.03695E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 118.255 | mm | 0.473 | printed | second embodiment of the patent, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs slightly apart: it comes from a point 646.979 mm in front of
  the mirror (S = -646.979 in the patent).
- Check: from 0 to 45 degrees the focus along the scan line stays within 0.7 mm of the drum.
- The patent gives only the shape along the scan line for this example. It says that both surfaces
  are special toric surfaces, whose radius across the scan line is chosen freely. Here the surfaces
  are printed as if they were round; use the lens only along the scan line.
- The patent does not print the half field for this example. 45 degrees gives about the printed
  scanning width.
- The table was read by an AI from the text of the patent and traced before it was taken.
