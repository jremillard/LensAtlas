# Laser scanning lens, 1 element, 170.51 mm

- lens: US5563729A/embodiment-19
- source: US5563729A
- example: Embodiment 19, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 170.51
- half_field_deg: 52
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens that scans the beam of a laser printer over the drum, by Minolta. The light on
the turning mirror already runs together, so the lens can be weak and thin. The table runs from the
turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is μ - 1; the patent calls μ the conic constant.

## System

- Object at a distance of -235.997 from surface 1.
- Stop: 5.523 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.17 | 42.67 | 1.5722 | asphere |
| 2 | -40.286 | 148 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.491 | -2.3381E-05 | 9.6019E-10 | 5.0438E-13 | 9.263E-17 | -3.8919E-17 | 1.0917E-23 |
| 2 | -1.71817 | -3.7401E-06 | -4.6958E-10 | -8.8085E-13 | -3.793E-17 | 3.8461E-19 | -6.5222E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170.51 | mm | 0.682 | printed | data of Embodiment 19, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 52 deg | 108.75 | mm | 1.6 | printed | half of the scanning width L, in embodiment 19, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 148 | mm | 1.78 | printed | embodiment 19, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent gives only the shape along the scan line for this example. Here the surfaces are
  printed as if they were round; use the lens only along the scan line.
- The light on the turning mirror runs together towards a point 241.52 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 52 degrees: along the scan line the focus stays within 0.6 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
