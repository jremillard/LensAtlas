# Camera zoom lens, 3 elements, 29 to 43 mm

- lens: US5357374A/embodiment-1
- source: US5357374A
- example: Embodiment 1, Tables 1 and 2 in text.md
- type: camera zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 43
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only three plastic lenses for a cheap compact camera, with aspheric surfaces. The
groups move against each other. The focal length is 29 to 43 mm.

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
| 1 | 29 | 9.024 | 3 | 25.8 |
| 2 | 43 | 1.5 | 10.524 | 25.93 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.84 | 1.5 | 1.49212 / 57.6 | element 1, asphere |
| 2 | 15.772 | d2 | air | asphere |
| 3 | 5.419 | 3.5 | 1.49116 / 57.8 | element 2, asphere |
| 4 | 10.055 | d4 | air | asphere |
| 5 | 18.399 | 1.5 | 1.49116 / 57.8 | element 3 |
| 6 | 17.64 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 309.5007 | 1.80296E-04 | -4.71115E-06 | 2.32951E-08 |
| 2 | -2.99386 | 4.05448E-04 | -6.78387E-06 | 0 |
| 3 | -0.05012 | 2.26454E-04 | 5.00294E-05 | -2.36578E-06 |
| 4 | -0.6006 | 1.46203E-03 | 1.0096E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1, Tables 1 and 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.8 | mm | 0.12 | printed | Embodiment 1, Tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 43 | mm | 0.172 | printed | Embodiment 1, Tables 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.93 | mm | 0.12 | printed | Embodiment 1, Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheric surfaces stands in the patent as a picture. The conic constant here is
  K - 1 ("eccentricity" K, 1 for a sphere); with K itself the rays do not meet.
- No F-number is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
