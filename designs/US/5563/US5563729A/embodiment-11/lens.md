# Laser scanning lens, 1 element, 400 mm

- lens: US5563729A/embodiment-11
- source: US5563729A
- example: Embodiment 11, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 400
- half_field_deg: 28.1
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

## System

- Object at a distance of -280.03 from surface 1.
- Stop: 99.97 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.94 | 15 | 1.5722 |  |
| 2 | 774.94 | 153.4 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 6.031E-08 | -1.025E-12 | -6.816E-17 | -6.511E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 1.6 | printed | data of Embodiment 11, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 28.1 deg | 109 | mm | 1.1 | printed | half of Y, in embodiment 11, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 153.4 | mm | 1.84 | printed | embodiment 11, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent gives only the shape along the scan line for this example. Here the surfaces are
  printed as if they were round; use the lens only along the scan line.
- The light on the turning mirror runs together towards a point 380 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 28.1 degrees: along the scan line the focus stays within 0.5 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
