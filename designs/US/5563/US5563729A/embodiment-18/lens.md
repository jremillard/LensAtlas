# Laser scanning lens, 1 element, 218.54 mm

- lens: US5563729A/embodiment-18
- source: US5563729A
- example: Embodiment 18, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 218.54
- half_field_deg: 50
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

- Object at a distance of -221.62 from surface 1.
- Stop: 19.9 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1300.7 | 17.74 | 1.5722 | asphere |
| 2 | -114.65 | 108 | air | asphere |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 54.853 | -1.1714E-05 | -2.3242E-09 | 2.4488E-13 | -1.0597E-16 | -1.4867E-17 | 9.3616E-23 |
| 2 | 11.53 | -4.03E-06 | -5.4552E-11 | -1.7216E-12 | -3.793E-17 | 2.0358E-18 | -1.9845E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 218.54 | mm | 0.874 | printed | data of Embodiment 18, in text.md |
| h | height of the chief ray on the drum along the scan line | mirror turned so that the beam leaves at 50 deg | 109 | mm | 1.6 | printed | half of the scanning width L, in embodiment 18, text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 108 | mm | 1.3 | printed | embodiment 18, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Two misprints are corrected: r2 is -114.65 instead of -144.65 (that gives the printed focal length
  and image distance), and a010 of surface 2 is -0.3793e-16 instead of -0.3793e-5, as in embodiments
  17 and 19. Then the focus stays on the drum over the whole scan.
- The patent gives only the shape along the scan line for this example. Here the surfaces are
  printed as if they were round; use the lens only along the scan line.
- The light on the turning mirror runs together towards a point 241.52 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 50 degrees: along the scan line the focus stays within 0.8 mm of the drum.
- The table was read by an AI from the text of the patent and traced before it was taken.
