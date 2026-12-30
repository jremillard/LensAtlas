# Laser scanning lens, 1 element, 400 mm

- lens: US5563729A/embodiment-16
- source: US5563729A
- example: Embodiment 16, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 400
- half_field_deg: 26.1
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

- Object at a distance of -350 from surface 1.
- Stop: 100 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 26.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.07 | 15 | 1.5722 |  |
| 2 | 797.67 | 175.2 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 6.656E-08 | -1.056E-12 | -7.678E-17 | -6.507E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 400 | mm | 1.6 | printed | data of Embodiment 16, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 26.1 deg | 109 | mm | 1.1 | printed | half of Y, in embodiment 16, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 175.2 | mm | 2.1 | printed | embodiment 16, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- d3: the patent prints 174.2. The printed distance L = 290.2 from the mirror to the drum needs
  175.2, and the focus lies there.
- w: this patent prints 54.2 degrees, US5721631A of the same family 52.2. The smaller one gives the
  printed image height of 109 mm.
- The patent gives only the shape along the scan line for this example. Here the surfaces are
  printed as if they were round; use the lens only along the scan line.
- The light on the turning mirror runs together towards a point 450 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 26.1 degrees: along the scan line the focus stays within 0.3 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
