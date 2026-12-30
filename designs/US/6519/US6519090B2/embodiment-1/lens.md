# Thin eyepiece of a display worn on the head, folded by polarized light, 12 mm

- lens: US6519090B2/embodiment-1
- source: US6519090B2
- example: Embodiment 1 in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Minolta from the patent "Eyepiece optical system" for a small transmission display.
The light goes back and forth between a half mirror and a reflecting polarizer, which makes the
eyepiece thin. The focal length is 12.00 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The patent prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use a pupil of 4 mm at the eye
  for drawings.
- Field: not given in the text.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 14 | air | pupil of the eye |
| 2 | even asphere | 28.807 | 1.047 | 1.4914 | element 1 |
| 3 | sphere | infinity | 0.1 | 1.5834 | polarizer |
| 4 | sphere | infinity | 0.1 | 1.5834 | reflecting polarizer |
| 5 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate |
| 6 | sphere | infinity | 3.718 | air |  |
| 7 | sphere | -25.05 | -3.718 | mirror | half mirror on the face of element 2 |
| 8 | sphere | infinity | -0.2 | 1.5834 | quarter-wave plate, second pass |
| 9 | sphere | infinity | -0.1 | 1.5834 | reflecting polarizer, second pass |
| 10 | sphere | infinity | 0.1 | mirror |  |
| 11 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate, third pass |
| 12 | sphere | infinity | 3.718 | air |  |
| 13 | sphere | -25.05 | 2 | 1.6204 | element 2 |
| 14 | sphere | 34.495 | 1 | air |  |
| 15 | sphere | infinity | 0.2 | 1.5834 | quarter-wave plate |
| 16 | sphere | infinity | 0.1 | 1.5834 | polarizer |
| 17 | sphere | infinity | 0.1009 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.67579509E-06 | 2.19842638E-06 | -6.5283516E-08 | 6.5296445E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mirror_distance | path from the half mirror (surface 7) to the reflecting polarizer (surface 10) |  | 4.018 | mm | 0.001 | printed | sum of three distances in the table of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display, as the patent prints it. The light goes three times
  through the space between the half mirror (surface 7, the front of element 2) and the reflecting
  polarizer (surface 10).
- The distance of the display behind surface 17 is not printed. Here it is the paraxial focus, 0.10
  mm; the focal length comes out as 12.000 mm.
- Misprint corrected: the radius of surface 7 is -25.050, the patent text has 25.050. It is the same
  face as surface 13, printed with -25.050, and the second embodiment prints the minus sign for
  both. Only then the focal length is 12.000 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
