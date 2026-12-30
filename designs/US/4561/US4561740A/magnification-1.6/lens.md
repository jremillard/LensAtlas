# Speaker desk projector, 1.6 times, without the two extra lenses

- lens: US4561740A/magnification-1.6
- source: US4561740A
- example: TABLE 1 without lenses 3 and 7, text (29)
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a desk for a speaker. A drawing or a slide on top of the desk is projected onto a
screen in its front, seen from behind. Two flat plastic lenses with fine rings (Fresnel) gather the
light under the slide, and three glass lenses form the picture. Two extra lenses can be put into the
light for a larger picture, without a new focus. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3.201 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.03 | 1.4913 / 57.8 | element 1 |
| 2 | -205.4232 | 17.46 | air | Fresnel surface, asphere |
| 3 | 178.2214 | 2.03 | 1.4913 / 57.8 | element 2, Fresnel surface, asphere |
| 4 | infinity | 478.9 | air |  |
| 5 | 112.047 | 12.55 | 1.5225 / 59.48 | element 4 |
| 6 | -112.047 | 7.1 | air |  |
| 7 | -59.44 | 3.65 | 1.5814 / 40.85 | element 5 |
| 8 | 221.433 | 6.818 | air |  |
| 9 | -99.45 | 11.12 | 1.5311 / 62.15 | element 6 |
| 10 | -50.9 | 764.791 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.90131 | 1.41E-10 | 4.27E-15 |
| 3 | 0.88711 | -5.18E-10 | -1.01E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1.6 |  | 0.012 | printed | text (29) |
| track | distance from object to image |  | 1316.2 | mm | 0.05 | printed | text (29) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The back focus of 3.201 mm in the text is the distance from the slide to the first lens.
- The last thickness is the printed distance from object to image minus all other distances.
- Without the two extra lenses the light of a far object leaves nearly parallel: the focal length is
  about 27 m. The text calls this afocal.
- For rays near the axis the picture lies 6.4 mm behind the screen, less than 1 % of the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
