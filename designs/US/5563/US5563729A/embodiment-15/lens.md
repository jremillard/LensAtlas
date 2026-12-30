# Laser scanning lens, 1 element, 450 mm

- lens: US5563729A/embodiment-15
- source: US5563729A
- example: Embodiment 15, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 450
- half_field_deg: 23.95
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

- Object at a distance of -400 from surface 1.
- Stop: 100 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 23.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.74 | 10 | 1.5722 |  |
| 2 | 292.93 | 201.5 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.031E-07 | -9.388E-13 | -6.945E-17 | -6.956E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 450 | mm | 1.8 | printed | data of Embodiment 15, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 23.95 deg | 109 | mm | 1.1 | printed | half of Y, in embodiment 15, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 201.5 | mm | 2.42 | printed | embodiment 15, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent gives only the shape along the scan line for this example. Here the surfaces are
  printed as if they were round; use the lens only along the scan line.
- The light on the turning mirror runs together towards a point 500 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 23.95 degrees: along the scan line the focus stays within 0.4 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
