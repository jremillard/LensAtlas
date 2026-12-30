# Camera zoom lens, 3 elements, 29 to 42.97 mm

- lens: US5357374A/embodiment-3
- source: US5357374A
- example: Embodiment 3, Tables 5 and 6 in text.md
- type: camera zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 42.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only three plastic lenses for a cheap compact camera, with aspheric surfaces. The
groups move against each other. The focal length is 29 to 42.97 mm.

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
| 1 | 29 | 4.62 | 1.58 | 24.49 |
| 2 | 42.97 | 1.5 | 3.5 | 32.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.155 | 1.5 | 1.5336 / 40.8 | element 1, asphere |
| 2 | 3.664 | d2 | air | asphere |
| 3 | 4.088 | 3.7 | 1.49116 / 57.6 | element 2, asphere |
| 4 | 5.652 | d4 | air | asphere |
| 5 | 11.67 | 1.5 | 1.49116 / 57.6 | element 3, asphere |
| 6 | 31.048 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.12558 | -7.1136E-04 | -4.2622E-06 | 1.90307E-07 | -2.3773E-09 |
| 2 | -1.83774 | -1.2195E-03 | -4.05204E-06 | -6.3101E-07 | 5.4171E-09 |
| 3 | -1.136149 | -3.3942E-05 | 5.7651E-06 | -1.3395E-06 | 0 |
| 4 | 2.449 | -7.8431E-05 | -3.02E-04 | 0 | 2.784E-07 |
| 5 | 2.19899 | -1.4357E-04 | -2.4444E-04 | 4.97866E-05 | -2.9364E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 3, Tables 5 and 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 24.49 | mm | 0.12 | printed | Embodiment 3, Tables 5 and 6 in text.md |
| f_2 | focal length | position 2 | 42.97 | mm | 0.172 | printed | Embodiment 3, Tables 5 and 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.9 | mm | 0.12 | printed | Embodiment 3, Tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Second check: all single misprints of the aspheric table (digit, sign, power of ten) were traced
  in both positions at f/8; none makes the lens sharp, so more than one number is wrong.
- The formula of the aspheric surfaces stands in the patent as a picture. The conic constant here is
  K - 1 ("eccentricity" K, 1 for a sphere) as in the other two embodiments.
- No F-number is printed.
- With the printed aspheric terms the lens is not sharp: at f/8 the edge rays cross the axis 2 to 6
  mm away from the focus. A power of ten or a sign is probably misprinted; the text does not show
  which one. Focal lengths and image distances are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
