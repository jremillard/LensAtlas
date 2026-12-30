# Speaker desk projector, 2.4 times, with the two extra lenses

- lens: US4561740A/magnification-2.4
- source: US4561740A
- example: TABLE 1
- type: projection lens
- elements: 7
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

- Object at a distance of 3.331 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.03 | 1.4913 / 57.8 | element 1 |
| 2 | -205.4232 | 17.46 | air | Fresnel surface, asphere |
| 3 | 178.2214 | 2.03 | 1.4913 / 57.8 | element 2, Fresnel surface, asphere |
| 4 | infinity | 432.4 | air |  |
| 5 | 62.941 | 8 | 1.5168 / 64.17 | element 3 |
| 6 | 127.001 | 38.5 | air |  |
| 7 | 112.047 | 12.55 | 1.5225 / 59.48 | element 4 |
| 8 | -112.047 | 7.1 | air |  |
| 9 | -59.44 | 3.65 | 1.5814 / 40.85 | element 5 |
| 10 | 221.433 | 6.818 | air |  |
| 11 | -99.45 | 11.12 | 1.5311 / 62.15 | element 6 |
| 12 | -50.9 | 6.55 | air |  |
| 13 | -71.25 | 3 | 1.5168 / 64.17 | element 7 |
| 14 | -234.048 | 761.521 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.90131 | 1.41E-10 | 4.27E-15 |
| 3 | 0.88711 | -5.18E-10 | -1.01E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 597.77 | mm | 2.39 | printed | text (28) |
| magnification | magnification |  | -2.4 |  | 0.012 | printed | text (28) |
| track | distance from object to image |  | 1316.06 | mm | 0.05 | printed | text (28) |
| f_3 | focal length of element 3 alone |  | 231.6 | mm | 0.926 | printed | TABLE 1 |
| f_4 | focal length of element 4 alone |  | 109.32 | mm | 0.437 | printed | TABLE 1 |
| f_5 | focal length of element 5 alone |  | -80.22 | mm | 0.321 | printed | TABLE 1 |
| f_6 | focal length of element 6 alone |  | 181.87 | mm | 0.727 | printed | TABLE 1 |
| f_7 | focal length of element 7 alone |  | -199.59 | mm | 0.798 | printed | TABLE 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The back focus of 3.331 mm in the text is the distance from the slide to the first lens.
- The last thickness is the printed distance from object to image minus all other distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
