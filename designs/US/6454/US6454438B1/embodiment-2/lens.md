# Illumination lens of a liquid crystal projector, relay with Fresnel lens, 5 elements

- lens: US6454438B1/embodiment-2
- source: US6454438B1
- example: Embodiment 2 in text.md
- type: illumination lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -454.79
- wavelength_um: 0.5876
- reading: AI

## Description

An illumination lens by Canon Kabushiki Kaisha from the patent "Illuminating apparatus and
projector". It has 5 elements and 1 aspheric surface. The focal length is -454.79 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 42 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.06531 | 7.3 | 1.51633 / 64.15 | element 1 |
| 2 | -12.49949 | 0.2 | air |  |
| 3 | 38.63656 | 5.85 | 1.51633 / 64.15 | element 2 |
| 4 | -29.74778 | 16.48378 | air |  |
| 5 | infinity | 8.5505 | air | stop |
| 6 | 119.3849 | 8.25 | 1.51633 / 64.15 | element 3 |
| 7 | -20.879 | 1.24 | air |  |
| 8 | -17.13828 | 2 | 1.620041 / 36.26 | element 4 |
| 9 | -34.36399 | 95.99 | air |  |
| 10 | infinity | 2.5 | 1.49171 / 57.4 | element 5 |
| 11 | -56.75 | 114.718 | air | Fresnel surface, to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 11 | -0.522915 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of the first group, surfaces 1 to 4 |  | 16 | mm | 0.12 | printed | calculated from the printed ratio f_1 /f = 0.83, Numerical Value Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the image of the lamp at the end of the integrator (42 mm in front of surface
  1) to the liquid crystal panel, the last thickness. The first group makes a second image of the
  lamp near the stop.
- The patent only prints the ratio of the focal lengths of the first group and the relay (surfaces 1
  to 9): 0.83. The table gives 15.95 / 19.28 = 0.827.
- The last lens is a Fresnel lens. Its surface is flat: light meets it at the vertex plane and is
  bent as if it had the slope of the curve at that height.
- The mirrors that split the colors are left out in the patent too.
- The table was read by an AI from the text of the patent and traced before it was taken.
