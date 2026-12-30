# Light meter lens of a reflex camera, one element, 6.7 mm

- lens: US6314247B1/light-meter-lens
- source: US6314247B1
- example: Light meter table in text.md
- type: condenser lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.73
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of the light meter in a reflex camera by Asahi (Pentax) from the patent "View finder device
having compact structure". It images part of the focusing screen onto a light sensor behind a cover
glass. The focal length is 6.73 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints no Abbe numbers for this lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 61.35 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an aperture diameter of 2 mm
  at surface 1 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.94 | 2.5 | 1.58547 | element 1, asphere |
| 2 | infinity | 4.91 | air |  |
| 3 | infinity | 1.6 | 1.51633 | cover glass of the sensor |
| 4 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.47 | -5.9E-04 | 1.06E-05 | -7.6E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | distance of the sensor behind the last surface |  | 0 | mm | 0.05 | printed | surface 104 of the light meter table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts from the exit face of the prism as surface 100; surface 1 here is its surface
  101, 2.29 mm behind the prism.
- The object is the middle of the focusing screen, about 61.35 mm in front of the lens: the printed
  s of 60.06 and the way behind the prism. A millimeter more or less moves the image by only 0.02
  mm.
- The sensor lies directly behind the cover glass; the image is calculated 0.017 mm behind it, 0.123
  times the size.
- The table was read by an AI from the text of the patent and traced before it was taken.
