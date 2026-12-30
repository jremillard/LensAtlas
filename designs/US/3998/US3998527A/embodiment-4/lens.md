# Camera lens, 4 elements, 1 mm

- lens: US3998527A/embodiment-4
- source: US3998527A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A short wide-angle lens by Olympus for a small camera, in numbers for a focal length of 1. A
cemented doublet, a single positive lens and a hollow negative lens near the film, which makes the
whole lens shorter than its focal length. One face of the last lens is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.04915 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.22114 | 0.1011 | 1.67 / 57.3 | element 1 |
| 2 | -0.42318 | 0.0144 | 1.834 / 37.2 | element 2 |
| 3 | 0.32388 | 0.0983 | air |  |
| 4 | 1.22274 | 0.0491 | 1.66672 / 48.3 | element 3 |
| 5 | -0.64515 | 0.1011 | air |  |
| 6 | -0.16128 | 0.0433 | 1.51633 / 64.2 | element 4, asphere |
| 7 | -0.30438 | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.133E+00 | -8.612E+02 | 6.481E+04 | -3.608E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.514 | mm | 0.006 | printed | Embodiment 4 in text.md |
| f1 | focal length of the first component | d line | 1.502 | mm | 0.006 | printed | below the table of Embodiment 4 |
| f3 | focal length of the third component | d line | -0.741 | mm | 0.004 | printed | below the table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for a focal length of 1. The aspheric terms E, F, G and H of surface
  6 stand behind the table (powers 4, 6, 8 and 10).
- The printed telephoto ratio, 0.922, is the length from the first surface to the image; the table
  gives 0.9213.
- The stop lies between the first and the second component (surfaces 3 and 4); the patent does not
  tell where, so the middle of the space is used. The field is 62 degrees or more.
- The patent prints F = 0.8612 x 10^3 without a minus sign. It is negative in the other five
  embodiments, and with the minus sign the picture at 31 degrees is flat like theirs (0.02 instead
  of 0.18 off). Read as negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
