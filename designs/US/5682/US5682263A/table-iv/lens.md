# Lens with a liquid between two fused silica lenses for ultraviolet to infrared, table IV

- lens: US5682263A/table-iv
- source: US5682263A
- example: Table IV, in text.md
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
| 1 | -16.79956 | 0.37592 | 1.458464/67.82 | fused silica |
| 2 | 101.35108 | 0.4699 | 1.296386/100.98 | liquid 295990 (perfluorocarbon, Cargille) |
| 3 | -2.32918 | 0.37592 | 1.458464/67.82 | fused silica |
| 4 | -3.4417 | 26.32202 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | best focus of the full aperture | 26.32202 | mm | 0.526 | printed | Table IV |

## Printed but not compared

- The refractive indexes at other wavelengths and the plots of the ray errors: see
  [text.md](../text.md).

## Notes

- The paraxial image lies 0.25 mm behind the printed one. The table is for the best focus of the
  full aperture, where the edge rays cross the axis earlier (spherical aberration). At about F/10
  the path difference then agrees with the size the patent gives, so the tolerance is 2 percent.
- The aperture and the field are not told in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
