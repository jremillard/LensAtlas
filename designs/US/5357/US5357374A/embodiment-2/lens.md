# Camera zoom lens, 3 elements, 28.839 to 44.8 mm

- lens: US5357374A/embodiment-2
- source: US5357374A
- example: Embodiment 2, Tables 3 and 4 in text.md
- type: camera zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.839 to 44.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only three plastic lenses for a cheap compact camera, with aspheric surfaces. The
groups move against each other. The focal length is 28.8 to 44.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 28.839 | 7.87 | 1.84 | 26.304 |
| 2 | 44.8 | 1.5 | 13.04 | 25.788 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.73 | 1.5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | 17.309 | d2 | air | asphere |
| 3 | 5.318 | 3.68 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 9.915 | d4 | air | asphere |
| 5 | 15.631 | 2 | 1.49023 / 57.6 | element 3, asphere |
| 6 | 15.932 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 173.0964 | 1.3133E-04 | -2.1613E-08 | 1.2E-10 |
| 2 | -7.64534 | 3.85144E-04 | -4.3724E-08 | -4.3818E-12 |
| 3 | 0.35426 | -2.59249E-05 | 6.2163E-11 | -6.6749E-16 |
| 4 | 1.54619 | 1.21285E-03 | 1.477702E-04 | 1.6323E-12 |
| 5 | 0 | -5.25263E-06 | -3.48594E-08 | 8.0644E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.839 | mm | 0.115 | printed | Embodiment 2, Tables 3 and 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 26.304 | mm | 0.12 | printed | Embodiment 2, Tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 44.8 | mm | 0.179 | printed | Embodiment 2, Tables 3 and 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.788 | mm | 0.12 | printed | Embodiment 2, Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheric surfaces stands in the patent as a picture. The conic constant here is
  K - 1 ("eccentricity" K, 1 for a sphere); with K itself the rays do not meet.
- No F-number is printed.
- The patent prints a2 of surface 4 as 14777.02 x 10^-7. With it light at f/8 misses the image by 15
  mm along the axis; with 1477.702 x 10^-7 it is as sharp as embodiment 1. Read as a slipped decimal
  point.
- The image surface is curved, with a radius of -170 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
