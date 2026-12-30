# Laser scanning lens, 1 element, 179.979 mm

- lens: US5875051A/second-embodiment-example-10
- source: US5875051A
- example: Second embodiment, Example 10, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 179.979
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

- Object at a distance of -370.557 from surface 1.
- Stop: 42.725 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.976 | 17.897 | 1.51933 | asphere |
| 2 | -171.592 | 114.304 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.03422 | -4.91745E-07 | -1.83806E-11 | 1.63101E-14 | -8.38595E-19 |
| 2 | 4.60861 | -3.38197E-08 | 3.65873E-11 | -5.14531E-14 | 1.28251E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 179.979 | mm | 0.72 | printed | second embodiment of the patent, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs together towards a point 413.282 mm behind the mirror (S in
  the patent), so the object distance is negative.
- D1 of surface 1: the patent prints 8.38595e-19. With a minus sign, as in Examples 8, 9 and 11, the
  focus stays on the drum; with the printed sign it is 37 mm off at 45 degrees.
- Check: from 0 to 45 degrees the focus along the scan line stays within 0.7 mm of the drum.
- The patent gives only the shape along the scan line for this example. It says that both surfaces
  are special toric surfaces, whose radius across the scan line is chosen freely. Here the surfaces
  are printed as if they were round; use the lens only along the scan line.
- The patent does not print the half field for this example. 45 degrees gives about the printed
  scanning width.
- The table was read by an AI from the text of the patent and traced before it was taken.
