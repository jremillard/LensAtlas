# Lens with a liquid between two fused silica lenses for ultraviolet to infrared, table 11

- lens: US5627674A/table-11
- source: US5627674A
- example: Table 11, in text.md
- type: objective
- elements: 3
- surfaces: s, p, h, e, r, e
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented lens of three parts for light from the ultraviolet (0.25 micrometers) to the near
infrared, by Lockheed. The middle part is a liquid, held between two thin lenses of fused silica.
The liquid keeps all colors in nearly one focus. The focal length is about one inch.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2695068 | 0.3640836 | 1.458464/67.82 | fused silica |
| 2 | 6.4965326 | 0.3808984 | 1.317242/102.26 | liquid 312102 (fluorocarbon) |
| 3 | -4.3070272 | 0.3640836 | 1.458464/67.82 | fused silica |
| 4 | -6.5868804 | 25.4508254 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | best focus of the full aperture | 25.45083 | mm | 0.509 | printed | Table 11 |

## Printed but not compared

- The refractive indexes at other wavelengths and the plots of the ray errors: see
  [text.md](../text.md).

## Notes

- The paraxial image lies 0.03 mm behind the printed one. The table is for the best focus of the
  full aperture, where the edge rays cross the axis earlier (spherical aberration). The tolerance is
  therefore 2 percent.
- The aperture and the field are not told in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
