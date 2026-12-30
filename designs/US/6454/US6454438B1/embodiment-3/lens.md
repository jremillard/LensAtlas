# Illumination lens of a liquid crystal projector, relay with Fresnel lens, 6 elements

- lens: US6454438B1/embodiment-3
- source: US6454438B1
- example: Embodiment 3 in text.md
- type: illumination lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -180.46
- wavelength_um: 0.5876
- reading: AI

## Description

An illumination lens by Canon Kabushiki Kaisha from the patent "Illuminating apparatus and
projector". It has 6 elements and 1 aspheric surface. The focal length is -180.46 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 36 from surface 1.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last surface, the liquid crystal panel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18 | 1.51805 / 64.2 | element 1 |
| 2 | -15.523 | 0.2 | air |  |
| 3 | -61.303 | 10 | 1.51805 / 64.2 | element 2 |
| 4 | -23.035 | 0.2 | air |  |
| 5 | infinity | 8.5 | 1.51805 / 64.2 | element 3 |
| 6 | -30.911 | 0.2 | air |  |
| 7 | 74.442 | 9.05 | 1.51805 / 64.2 | element 4 |
| 8 | -41.869 | 0.67 | air |  |
| 9 | -36.469 | 2.8 | 1.69362 / 31.1 | element 5 |
| 10 | infinity | 10 | air |  |
| 11 | infinity | 99 | air | plane of the image of the lamp |
| 12 | 48.268 | 2.5 | 1.49354 / 57.4 | Fresnel surface, element 6, asphere |
| 13 | infinity | 90 | air |  |
| 14 | infinity | 6.39 | 1.49164 / 64.1 | plate in front of the panel |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.334694 | -1.85104E-06 | -1.75339E-09 | -3.80001E-12 | -2.06031E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| lamp | distance from surface 11 to the image of the lamp made by surfaces 1 to 10 |  | 0 | mm | 0.5 | printed | plane of surface 11, Numerical Value Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the indices of surfaces 5 to 9 stand one line too low. As printed one lens is
  0.2 mm thick, another one 0.67 mm, and air fills the thick spaces between surfaces that fit
  together. Moved up by one line the lenses are plano-convex (8.5 mm thick), biconvex (9.05 mm) and
  plano-concave of flint glass (2.8 mm), as in the other embodiments. The image of the lamp then
  falls 0.34 mm behind the flat surface 11, and the Fresnel lens 99 mm behind it, focal length 97.8
  mm, sends the light on parallel.
- The table runs from the image of the lamp at the end of the integrator (36 mm in front of surface
  1) to the liquid crystal panel, the last surface.
- The first surface of the Fresnel lens is flat: light meets it at the vertex plane and is bent as
  if it had the slope of the curve at that height.
- The stop is not marked in the table; the plane of the image of the lamp is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
